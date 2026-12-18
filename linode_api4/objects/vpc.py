from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any, Dict, List, Optional, Union

from linode_api4.errors import UnexpectedResponseError
from linode_api4.objects import Base, DerivedBase, Property, Region
from linode_api4.objects.base import _flatten_request_body_recursive
from linode_api4.objects.networking import VPCIPAddress
from linode_api4.objects.serializable import JSONObject
from linode_api4.paginated_list import PaginatedList
from linode_api4.util import drop_null_keys


class VPCType(StrEnum):
    """
    VPCType represents the supported VPC types.
    """

    regular = "regular"
    rdma = "rdma"


@dataclass
class VPCIPv4DefaultRange(JSONObject):
    """
    VPCIPv4DefaultRange represents the default settings for the internal and forbidden IPv4 address ranges in VPCs.
    """

    default_ipv4_ranges: Optional[List[str]] = None
    forbidden_ipv4_ranges: Optional[List[str]] = None


@dataclass
class VPCIPv4RangeOptions(JSONObject):
    """
    VPCIPv4RangeOptions is used to specify an IPv4 range when creating or updating a VPC.
    """

    range: Optional[str] = None


@dataclass
class VPCIPv4Range(JSONObject):
    """
    VPCIPv4Range represents a single VPC IPv4 range.
    """

    put_class = VPCIPv4RangeOptions

    range: str = ""


@dataclass
class VPCIPv6RangeOptions(JSONObject):
    """
    VPCIPv6RangeOptions is used to specify an IPv6 range when creating or updating a VPC.
    """

    range: str = ""
    allocation_class: Optional[str] = None


@dataclass
class VPCIPv6Range(JSONObject):
    """
    VPCIPv6Range represents a single VPC IPv6 range.
    """

    put_class = VPCIPv6RangeOptions

    range: str = ""


@dataclass
class VPCSubnetIPv6RangeOptions(JSONObject):
    """
    VPCSubnetIPv6RangeOptions is used to specify an IPv6 range when creating or updating a VPC subnet.
    """

    range: str = ""


@dataclass
class VPCSubnetIPv6Range(JSONObject):
    """
    VPCSubnetIPv6Range represents a single VPC subnet IPv6 range.
    """

    put_class = VPCSubnetIPv6RangeOptions

    range: str = ""


@dataclass
class VPCSubnetLinodeInterface(JSONObject):
    id: int = 0
    config_id: Optional[int] = None
    active: bool = False


@dataclass
class VPCSubnetLinode(JSONObject):
    id: int = 0
    interfaces: Optional[List[VPCSubnetLinodeInterface]] = None


@dataclass
class VPCSubnetDatabase(JSONObject):
    id: int = 0
    ipv4_range: Optional[str] = None
    ipv6_ranges: Optional[List[str]] = None


@dataclass
class VPCSubnetNATGatewayOptions(JSONObject):
    """
    VPCSubnetNATGatewayOptions is used to specify a NAT Gateway when creating or updating a VPC subnet.

    To attach or change the NAT Gateway on a subnet, set ``id`` to the ID of the target NAT Gateway::

        subnet.natgateway = VPCSubnetNATGatewayOptions(id=42)
        subnet.save()

    To disconnect the NAT Gateway from a subnet, set ``id`` to ``None`` (or :any:`ExplicitNullValue`)::

        subnet.natgateway = VPCSubnetNATGatewayOptions(id=None)
        subnet.save()

    To update other fields without touching the NAT Gateway, simply do not modify the ``natgateway``
    attribute before calling ``save()``.
    """

    # Ensure ``id`` is always included in the serialized payload so that
    # ``VPCSubnetNATGatewayOptions(id=None)`` produces ``{"id": null}`` which
    # signals the API to disconnect the NAT Gateway from the subnet.
    always_include = {"id"}

    id: Optional[int] = None


@dataclass
class VPCSubnetNATGatewayPortsetPort(JSONObject):
    start: int = 0
    end: int = 0


@dataclass
class VPCSubnetNATGatewayPortset(JSONObject):
    address: str = ""
    ports: List[VPCSubnetNATGatewayPortsetPort] = field(default_factory=list)


@dataclass
class VPCSubnetNATGateway(JSONObject):
    put_class = VPCSubnetNATGatewayOptions

    id: int = 0
    label: str = ""
    addresses: List[str] = field(default_factory=list)
    portset_assignments: int = 0
    portset_capacity: int = 0
    # NOTE: This field may not be available to all users.
    portsets: List[VPCSubnetNATGatewayPortset] = field(default_factory=list)


class VPCSubnet(DerivedBase):
    """
    An instance of a VPC subnet.

    API Documentation: https://techdocs.akamai.com/linode-api/reference/get-vpc-subnet
    """

    api_endpoint = "/vpcs/{vpc_id}/subnets/{id}"
    derived_url_path = "subnets"
    parent_id_name = "vpc_id"

    properties = {
        "id": Property(identifier=True),
        "label": Property(mutable=True),
        "ipv4": Property(),
        "ipv6": Property(json_object=VPCSubnetIPv6Range, unordered=True),
        "linodes": Property(json_object=VPCSubnetLinode, unordered=True),
        "databases": Property(json_object=VPCSubnetDatabase, unordered=True),
        "vpc_type": Property(),
        "natgateway": Property(json_object=VPCSubnetNATGateway, mutable=True),
        "created": Property(is_datetime=True),
        "updated": Property(is_datetime=True),
    }


class VPC(Base):
    """
    An instance of a VPC.

    API Documentation: https://techdocs.akamai.com/linode-api/reference/get-vpc
    """

    api_endpoint = "/vpcs/{id}"

    properties = {
        "id": Property(identifier=True),
        "label": Property(mutable=True),
        "description": Property(mutable=True),
        "region": Property(slug_relationship=Region),
        # Note that IPv4 VPCs may not currently be available to all users.
        "ipv4": Property(
            json_object=VPCIPv4Range, mutable=True, unordered=True
        ),
        "ipv6": Property(json_object=VPCIPv6Range, unordered=True),
        "subnets": Property(derived_class=VPCSubnet),
        "vpc_type": Property(),
        "created": Property(is_datetime=True),
        "updated": Property(is_datetime=True),
    }

    def subnet_create(
        self,
        label: str,
        ipv4: Optional[str] = None,
        ipv6: Optional[
            List[Union[VPCSubnetIPv6RangeOptions, Dict[str, Any]]]
        ] = None,
        natgateway: Optional[
            Union[VPCSubnetNATGatewayOptions, Dict[str, Any]]
        ] = None,
        **kwargs,
    ) -> VPCSubnet:
        """
        Creates a new Subnet object under this VPC.

        API Documentation: https://techdocs.akamai.com/linode-api/reference/post-vpc-subnet

        :param label: The label of this subnet.
        :type label: str
        :param ipv4: The IPv4 range of this subnet in CIDR format.
        :type ipv4: str
        :param ipv6: The IPv6 range of this subnet in CIDR format.
        :type ipv6: List[Union[VPCSubnetIPv6RangeOptions, Dict[str, Any]]]
        :param natgateway: The NAT gateway options for this subnet. NOTE: May not be available for all users.
        :type natgateway: VPCSubnetNATGatewayOptions
        """
        params = {
            "label": label,
            "ipv4": ipv4,
            "ipv6": ipv6,
        }

        params.update(kwargs)

        data = drop_null_keys(_flatten_request_body_recursive(params))

        # Preserve the ``{"id": null}`` detach signal separately: ``drop_null_keys``
        # is recursive and would otherwise strip an explicit ``id: None`` inside
        # ``natgateway``, collapsing the detach payload to ``{}``.
        if natgateway is not None:
            data["natgateway"] = _flatten_request_body_recursive(natgateway)

        result = self._client.post(
            "{}/subnets".format(VPC.api_endpoint),
            model=self,
            data=data,
        )
        self.invalidate()

        if not "id" in result:
            raise UnexpectedResponseError(
                "Unexpected response creating Subnet", json=result
            )

        d = VPCSubnet(self._client, result["id"], self.id, result)
        return d

    @property
    def ips(self) -> PaginatedList:
        """
        Get all the IP addresses under this VPC.

        API Documentation: https://techdocs.akamai.com/linode-api/reference/get-vpc-ips

        :returns: A list of VPCIPAddresses the acting user can access.
        :rtype: PaginatedList of VPCIPAddress
        """

        return self._client._get_and_filter(
            VPCIPAddress, endpoint="/vpcs/{}/ips".format(self.id)
        )
