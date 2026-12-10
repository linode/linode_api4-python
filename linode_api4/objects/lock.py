from dataclasses import dataclass
from enum import StrEnum

from linode_api4.objects.base import Base, Property
from linode_api4.objects.serializable import JSONObject

__all__ = ["LockType", "LockEntity", "Lock"]


class LockType(StrEnum):
    """
    LockType defines valid values for resource lock types.

    API Documentation: https://techdocs.akamai.com/linode-api/reference/get-resource-lock
    """

    cannot_delete = "cannot_delete"
    cannot_delete_with_subresources = "cannot_delete_with_subresources"


@dataclass
class LockEntity(JSONObject):
    """
    Represents the entity that is locked.

    API Documentation: https://techdocs.akamai.com/linode-api/reference/get-resource-lock
    """

    id: int = 0
    type: str = ""
    label: str = ""
    url: str = ""


class Lock(Base):
    """
    A resource lock that prevents deletion or modification of a resource.

    API Documentation: https://techdocs.akamai.com/linode-api/reference/get-resource-lock
    """

    api_endpoint = "/locks/{id}"

    properties = {
        "id": Property(identifier=True),
        "lock_type": Property(),
        "entity": Property(json_object=LockEntity),
    }
