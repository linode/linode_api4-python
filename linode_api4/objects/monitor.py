from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any, Dict, List, Optional, Union

from linode_api4.objects import DerivedBase
from linode_api4.objects.base import Base, Property
from linode_api4.objects.serializable import JSONObject

__all__ = [
    "AggregateFunction",
    "AlertChannel",
    "AlertDefinition",
    "AlertDefinitionChannel",
    "AlertDefinitionEntity",
    "AlertEntities",
    "AlertScope",
    "AlertType",
    "MonitorDashboard",
    "MonitorMetricsDefinition",
    "MonitorService",
    "MonitorServiceToken",
    "RuleCriteria",
    "TriggerConditions",
    "AkamaiObjectStorageLogsDestinationDetails",
    "AuditLogsStreamDetails",
    "AuthenticationType",
    "BasicAuthenticationDetails",
    "ClientCertificateDetails",
    "ContentType",
    "CustomHeader",
    "CustomHTTPSLogsDestinationDetails",
    "TrafficPeakDestinationAuthentication",
    "TrafficPeakLogsDestinationDetails",
    "DataCompressionType",
    "DestinationAuthentication",
    "LogsDestinationDetailsBase",
    "LogsDestination",
    "LogsDestinationHistory",
    "LogsDestinationStatus",
    "LogsDestinationType",
    "LogsStream",
    "LogsStreamHistory",
    "LogsStreamType",
    "LogsStreamStatus",
    "LogsStreamDetails",
    "LogsStreamDestination",
    "LogsStreamQuota",
]


class AggregateFunction(StrEnum):
    """
    Enum for supported aggregate functions.
    """

    min = "min"
    max = "max"
    avg = "avg"
    sum = "sum"
    count = "count"
    rate = "rate"
    increase = "increase"
    last = "last"


class ChartType(StrEnum):
    """
    Enum for supported chart types.
    """

    line = "line"
    area = "area"


class ServiceType(StrEnum):
    """
    Enum for supported service types.
    """

    dbaas = "dbaas"
    linode = "linode"
    lke = "lke"
    vpc = "vpc"
    nodebalancer = "nodebalancer"
    firewall = "firewall"
    object_storage = "object_storage"
    aclb = "aclb"
    net_load_balancer = "netloadbalancer"


class MetricType(StrEnum):
    """
    Enum for supported metric type
    """

    gauge = "gauge"
    counter = "counter"
    histogram = "histogram"
    summary = "summary"


class CriteriaCondition(StrEnum):
    """
    Enum for supported CriteriaCondition
    Currently, only ALL is supported.
    """

    all = "ALL"


class MetricUnit(StrEnum):
    """
    Enum for supported metric units.
    """

    COUNT = "count"
    PERCENT = "percent"
    BYTE = "byte"
    SECOND = "second"
    BITS_PER_SECOND = "bits_per_second"
    MILLISECOND = "millisecond"
    KB = "KB"
    MB = "MB"
    GB = "GB"
    RATE = "rate"
    BYTES_PER_SECOND = "bytes_per_second"
    PERCENTILE = "percentile"
    RATIO = "ratio"
    OPS_PER_SECOND = "ops_per_second"
    IOPS = "iops"
    KILO_BYTES_PER_SECOND = "kilo_bytes_per_second"
    SESSIONS_PER_SECOND = "sessions_per_second"
    PACKETS_PER_SECOND = "packets_per_second"
    KILO_BITS_PER_SECOND = "kilo_bits_per_second"


class DashboardType(StrEnum):
    """
    Enum for supported dashboard types.
    """

    standard = "standard"
    custom = "custom"


class AlertStatus(StrEnum):
    """
    Enum for supported alert status values.
    """

    AlertDefinitionStatusProvisioning = "provisioning"
    AlertDefinitionStatusEnabling = "enabling"
    AlertDefinitionStatusDisabling = "disabling"
    AlertDefinitionStatusEnabled = "enabled"
    AlertDefinitionStatusDisabled = "disabled"
    AlertDefinitionStatusFailed = "failed"


class LogsDestinationType(StrEnum):
    """
    The type of destination for logs data sync.
    """

    akamai_object_storage = "akamai_object_storage"
    custom_https = "custom_https"
    traffic_peak = "traffic_peak"


class AuthenticationType(StrEnum):
    none = "none"
    basic = "basic"


class DataCompressionType(StrEnum):
    gzip = "gzip"
    none = "None"


class ContentType(StrEnum):
    json = "application/json"
    json_utf8 = "application/json; charset=utf-8"


class LogsDestinationStatus(StrEnum):
    active = "active"
    inactive = "inactive"


@dataclass
class Filter(JSONObject):
    """
    Represents a filter in the filters list of a dashboard widget.
    """

    dimension_label: str = ""
    operator: str = ""
    value: str = ""


@dataclass
class DashboardWidget(JSONObject):
    """
    Represents a single widget in the widgets list.
    """

    metric: str = ""
    unit: MetricUnit = ""
    label: str = ""
    color: str = ""
    size: int = 0
    chart_type: ChartType = ""
    y_label: str = ""
    aggregate_function: AggregateFunction = ""
    group_by: Optional[List[str]] = None
    _filters: Optional[List[Filter]] = field(
        default=None, metadata={"json_key": "filters"}
    )

    def __getattribute__(self, name):
        """Override to handle the filters attribute specifically to avoid metaclass conflict."""
        if name == "filters":
            return object.__getattribute__(self, "_filters")
        return object.__getattribute__(self, name)

    def __setattr__(self, name, value):
        """Override to handle setting the filters attribute."""
        if name == "filters":
            object.__setattr__(self, "_filters", value)
        else:
            object.__setattr__(self, name, value)


@dataclass
class ServiceAlert(JSONObject):
    """
    Represents alert configuration options for a monitor service.
    """

    polling_interval_seconds: Optional[List[int]] = None
    evaluation_period_seconds: Optional[List[int]] = None
    scope: Optional[List[str]] = None


@dataclass
class Dimension(JSONObject):
    """
    Represents a single dimension in the dimensions list.
    """

    dimension_label: Optional[str] = None
    label: Optional[str] = None
    values: Optional[List[str]] = None


@dataclass
class MonitorMetricsDefinition(JSONObject):
    """
    Represents a single metric definition in the metrics definition list.

    API Documentation: https://techdocs.akamai.com/linode-api/reference/get-monitor-information
    """

    metric: str = ""
    label: str = ""
    metric_type: MetricType = ""
    unit: MetricUnit = ""
    scrape_interval: int = 0
    is_alertable: bool = False
    dimensions: Optional[List[Dimension]] = None
    available_aggregate_functions: Optional[List[AggregateFunction]] = None


class MonitorDashboard(Base):
    """
    Dashboard details.

    List dashboards: https://techdocs.akamai.com/linode-api/get-dashboards-all
    """

    api_endpoint = "/monitor/dashboards/{id}"
    properties = {
        "id": Property(identifier=True),
        "created": Property(is_datetime=True),
        "label": Property(),
        "service_type": Property(),
        "type": Property(),
        "group_by": Property(),
        "widgets": Property(json_object=DashboardWidget),
        "updated": Property(is_datetime=True),
    }


class MonitorService(Base):
    """
    Represents a single service type.
    API Documentation: https://techdocs.akamai.com/linode-api/reference/get-monitor-services

    """

    api_endpoint = "/monitor/services/{service_type}"
    id_attribute = "service_type"
    properties = {
        "service_type": Property(),
        "label": Property(),
        "alert": Property(json_object=ServiceAlert),
    }


@dataclass
class MonitorServiceToken(JSONObject):
    """
    A token for the requested service_type.

    API Documentation: https://techdocs.akamai.com/linode-api/reference/post-get-token
    """

    token: str = ""


@dataclass
class TriggerConditions(JSONObject):
    """
    Represents the trigger/evaluation configuration for an alert.

    Expected JSON example:
      "trigger_conditions": {
        "criteria_condition": "ALL",
        "evaluation_period_seconds": 60,
        "polling_interval_seconds": 10,
        "trigger_occurrences": 3
      }

    Fields:
      - criteria_condition: "ALL" (currently, only "ALL" is supported)
      - evaluation_period_seconds: seconds over which the rule(s) are evaluated
      - polling_interval_seconds: how often metrics are sampled (seconds)
      - trigger_occurrences: how many consecutive evaluation periods must match to trigger
    """

    criteria_condition: CriteriaCondition = CriteriaCondition.all
    evaluation_period_seconds: int = 0
    polling_interval_seconds: int = 0
    trigger_occurrences: int = 0


@dataclass
class DimensionFilter(JSONObject):
    """
    A single dimension filter used inside a Rule.

    Example JSON:
      {
        "dimension_label": "node_type",
        "label": "Node Type",
        "operator": "eq",
        "value": "primary"
      }
    """

    dimension_label: str = ""
    label: str = ""
    operator: str = ""
    value: Optional[str] = None


@dataclass
class Rule(JSONObject):
    """
    A single rule within RuleCriteria.
    Example JSON:
      {
        "aggregate_function": "avg",
        "dimension_filters": [ ... ],
        "label": "Memory Usage",
        "metric": "memory_usage",
        "operator": "gt",
        "threshold": 95,
        "unit": "percent"
      }
    """

    aggregate_function: Optional[Union[AggregateFunction, str]] = None
    dimension_filters: Optional[List[DimensionFilter]] = None
    label: str = ""
    metric: str = ""
    operator: str = ""
    threshold: Optional[float] = None
    unit: Optional[str] = None


@dataclass
class RuleCriteria(JSONObject):
    """
    Container for a list of Rule objects, matching the JSON shape:
      "rule_criteria": { "rules": [ { ... }, ... ] }
    """

    rules: Optional[List[Rule]] = None


@dataclass
class AlertDefinitionChannel(JSONObject):
    """
    Represents the notification channel set up for use with an alert.

    Fields:
      - id: int - Unique identifier for this notification channel.
      - label: str - Human-readable name for the alert channel.
      - type: str - Type of notification used with the channel. For a user alert definition, only `email` is supported.
      - url: str - URL for the channel that ends in the channel's id.
    """

    id: int = 0
    label: str = ""
    _type: str = field(default="", metadata={"json_key": "type"})
    url: str = ""


class AlertType(StrEnum):
    """
    Enumeration of alert origin types used by alert definitions.

    Values:
      - system: Alerts that originate from the system (built-in or platform-managed).
      - user: Alerts created and managed by users (custom alerts).

    The API uses this value in the `type` field of alert-definition responses.
    This enum can be used to compare or validate the `type` value when
    processing alert definitions.
    """

    system = "system"
    user = "user"


class AlertScope(StrEnum):
    """
    Scope values supported for alert definitions.
    """

    entity = "entity"
    region = "region"
    account = "account"


@dataclass
class AlertEntities(JSONObject):
    """
    Represents entity metadata for an alert definition.

    For entity scoped alerts, `entities` envelope contains the URL to list entities,
    a count, and a has_more_resources flag.
    For region/account scoped alerts, the `entities` are returned as an empty object.
    """

    url: str = ""
    count: int = 0
    has_more_resources: bool = False


@dataclass
class AlertDefinitionEntity(JSONObject):
    """
    Represents an entity associated with an alert definition.
    """

    id: str = ""
    label: str = ""
    url: str = ""
    _type: str = field(default="", metadata={"json_key": "type"})


class AlertDefinition(DerivedBase):
    """
    Represents an alert definition for a monitor service.

    API Documentation: https://techdocs.akamai.com/linode-api/reference/get-alert-definition
    """

    api_endpoint = "/monitor/services/{service_type}/alert-definitions/{id}"
    derived_url_path = "alert-definitions"
    parent_id_name = "service_type"
    id_attribute = "id"

    properties = {
        "id": Property(identifier=True),
        "service_type": Property(identifier=True),
        "label": Property(mutable=True),
        "severity": Property(mutable=True),
        "type": Property(mutable=True),
        "status": Property(mutable=True),
        "rule_criteria": Property(mutable=True, json_object=RuleCriteria),
        "trigger_conditions": Property(
            mutable=True, json_object=TriggerConditions
        ),
        "alert_channels": Property(json_object=AlertDefinitionChannel),
        "created": Property(is_datetime=True),
        "updated": Property(is_datetime=True),
        "updated_by": Property(),
        "created_by": Property(),
        "entity_ids": Property(mutable=True),
        "description": Property(mutable=True),
        "service_class": Property(alias_of="class"),
        "scope": Property(),
        "regions": Property(mutable=True),
        "entities": Property(json_object=AlertEntities),
        "channel_ids": Property(mutable=True),
        "group_by": Property(mutable=True),
    }


@dataclass
class EmailDetails(JSONObject):
    """
    Represents email-specific details for an alert channel.
    """

    usernames: Optional[List[str]] = None
    recipient_type: Optional[str] = None


@dataclass
class ChannelDetails(JSONObject):
    """
    Represents the details block for an AlertChannel, which varies by channel type.
    """

    email: Optional[EmailDetails] = None


@dataclass
class AlertInfo(JSONObject):
    """
    Represents a reference to alerts associated with an alert channel.
    Fields:
      - url: str - API URL to fetch the alerts for this channel
      - type: str - Type identifier (e.g., 'alerts-definitions')
      - alert_count: int - Number of alerts associated with this channel
    """

    url: str = ""
    _type: str = field(default="", metadata={"json_key": "type"})
    alert_count: int = 0


class AlertChannel(Base):
    """
    Represents an alert channel used to deliver notifications when alerts
    fire. Alert channels define a destination and configuration for
    notifications (for example: email lists, webhooks, PagerDuty, Slack, etc.).

    API Documentation: https://techdocs.akamai.com/linode-api/reference/get-notification-channels

    This class maps to the Monitor API's `/monitor/alert-channels` resource
    and is used by the SDK to list, load, and inspect channels.

    NOTE: Only read operations are supported for AlertChannel at this time.
    Create, update, and delete (CRUD) operations are not allowed.
    """

    api_endpoint = "/monitor/alert-channels/{id}"

    properties = {
        "id": Property(identifier=True),
        "label": Property(),
        "type": Property(),
        "channel_type": Property(),
        "details": Property(mutable=False, json_object=ChannelDetails),
        "alerts": Property(mutable=False, json_object=AlertInfo),
        "created": Property(is_datetime=True),
        "updated": Property(is_datetime=True),
        "created_by": Property(),
        "updated_by": Property(),
    }


@dataclass
class BasicAuthenticationDetails(JSONObject):
    """
    Includes additional parameters necessary to define basic authentication.
    """

    basic_authentication_user: Optional[str] = None
    basic_authentication_password: Optional[str] = None


@dataclass
class DestinationAuthentication(JSONObject):
    """
    Authentication details required to access the endpoint_url.
    """

    type: Optional[AuthenticationType] = None
    details: Optional[BasicAuthenticationDetails] = None


@dataclass
class TrafficPeakDestinationAuthentication(JSONObject):
    """
    Authentication details for a TrafficPeak destination.
    """

    details: Optional[BasicAuthenticationDetails] = None


@dataclass
class CustomHeader(JSONObject):
    """
    Pairs of parameters used to optionally include custom headers in the request.
    """

    name: str = ""
    value: str = ""


@dataclass
class ClientCertificateDetails(JSONObject):
    """
    Contains TLS client certificate information to additionally secure the connection.
    """

    client_ca_certificate: Optional[str] = None
    client_certificate: Optional[str] = None
    client_private_key: Optional[str] = None
    tls_hostname: Optional[str] = None


@dataclass
class LogsDestinationDetailsBase(JSONObject):
    """
    Base class for Logs Destination details.
    Use the factory method to instantiate the correct subclass based on destination type.
    """

    @classmethod
    def load_by_type(
        cls, dest_type: str, json_dict: dict
    ) -> Optional["LogsDestinationDetailsBase"]:
        """
        Factory method that instantiates the correct details subclass
        based on the destination type string.

        :param dest_type: The destination type (``akamai_object_storage``,
                          ``custom_https``, or ``traffic_peak``).
        :param json_dict: The raw JSON dict for the details block.
        :returns: A populated subclass instance, or None if json_dict is empty/None.
        """
        if not json_dict:
            return None

        if dest_type == LogsDestinationType.akamai_object_storage:
            return AkamaiObjectStorageLogsDestinationDetails.from_json(
                json_dict
            )
        elif dest_type == LogsDestinationType.custom_https:
            return CustomHTTPSLogsDestinationDetails.from_json(json_dict)
        elif dest_type == LogsDestinationType.traffic_peak:
            return TrafficPeakLogsDestinationDetails.from_json(json_dict)

        return None


@dataclass
class CustomHTTPSLogsDestinationDetails(LogsDestinationDetailsBase):
    """
    Represents the details block for custom_https LogsDestination type.
    """

    endpoint_url: str = ""
    authentication: Optional[DestinationAuthentication] = None
    data_compression: Optional[DataCompressionType] = None
    content_type: Optional[ContentType] = None
    custom_headers: Optional[List[CustomHeader]] = None
    client_certificate_details: Optional[ClientCertificateDetails] = None


@dataclass
class TrafficPeakLogsDestinationDetails(LogsDestinationDetailsBase):
    """
    Represents the details block for TrafficPeak LogsDestination type.
    """

    endpoint_url: str = ""
    authentication: Optional[TrafficPeakDestinationAuthentication] = None
    data_compression: Optional[DataCompressionType] = None
    content_type: Optional[ContentType] = None


@dataclass
class AkamaiObjectStorageLogsDestinationDetails(LogsDestinationDetailsBase):
    """
    Represents the details block for Akamai Object Storage LogsDestination type.
    Fields:
      - access_key_id: str - The unique identifier assigned to the Object Storage key required for authentication to the bucket.
      - bucket_name: str - The name of the Object Storage bucket.
      - host: str - The hostname where the Object Storage bucket can be accessed.
      - path: Optional[str] - The specific path in an Object Storage bucket where audit logs files are uploaded. May be absent or None in API responses.
    """

    access_key_id: str = ""
    access_key_secret: Optional[str] = None
    bucket_name: str = ""
    host: str = ""
    path: Optional[str] = None


class LogsDestinationHistory(Base):
    """
    Represents a read-only historical snapshot of a Logs Destination.

    API documentation: https://techdocs.akamai.com/linode-api/reference/get-destination-history
    """

    properties = {
        "created": Property(is_datetime=True),
        "created_by": Property(),
        "details": Property(),
        "id": Property(identifier=True),
        "label": Property(),
        "status": Property(),
        "type": Property(),
        "updated": Property(is_datetime=True),
        "updated_by": Property(),
        "version": Property(),
    }

    def _populate(self, json):
        super()._populate(json)

        if json and "details" in json and "type" in json:
            self._set(
                "details",
                LogsDestinationDetailsBase.load_by_type(
                    json["type"], json["details"]
                ),
            )


class LogsDestination(Base):
    """
    Represents a logs destination object.

    API documentation: https://techdocs.akamai.com/linode-api/reference/get-destination
    """

    api_endpoint = "/monitor/streams/destinations/{id}"

    properties = {
        "created": Property(is_datetime=True),
        "created_by": Property(),
        "details": Property(mutable=True),
        "id": Property(identifier=True),
        "label": Property(mutable=True),
        "status": Property(),
        "type": Property(),
        "updated": Property(is_datetime=True),
        "updated_by": Property(),
        "version": Property(),
    }

    def _populate(self, json):
        super()._populate(json)

        if json and "details" in json and "type" in json:
            self._set(
                "details",
                LogsDestinationDetailsBase.load_by_type(
                    json["type"], json["details"]
                ),
            )

    @property
    def history(self):
        """
        Retrieves the version history for this LogsDestination.

        API documentation: https://techdocs.akamai.com/linode-api/reference/get-destination-history
        """

        return self._client._get_objects(
            "{}/history".format(
                LogsDestination.api_endpoint.format(id=self.id)
            ),
            LogsDestinationHistory,
        )


class LogsStreamStatus(StrEnum):
    active = "active"
    inactive = "inactive"
    provisioning = "provisioning"
    deactivating = "deactivating"


class LogsStreamType(StrEnum):
    audit_logs = "audit_logs"
    lke_audit_logs = "lke_audit_logs"


@dataclass
class LogsStreamDetails(JSONObject):
    """
    Additional details for a logs stream.

    This object only applies to streams with a ``type`` of ``lke_audit_logs``.
    For ``audit_logs`` subtypes, use :any:`AuditLogsStreamDetails` instead.

    .. note::
        When updating a stream, any existing settings need to be included to
        maintain them. For example, if you're adding new ``cluster_ids`` to the
        stream, you also need to include any existing ones to maintain them.
        Run the Get a stream operation to review the existing ``details``
        settings for a stream before submitting an update.

    Fields:
      - cluster_ids: List of LKE enterprise cluster IDs to include in the stream.
                     Cannot be used when ``is_auto_add_all_clusters_enabled`` is ``True``.
      - is_auto_add_all_clusters_enabled: When ``True``, newly added LKE enterprise
                                          clusters on the account are automatically
                                          included in the stream.
    """

    cluster_ids: Optional[List[int]] = None
    is_auto_add_all_clusters_enabled: bool = False

    @classmethod
    def from_json(
        cls, json: Dict[str, Any]
    ) -> Optional[Union["LogsStreamDetails", "AuditLogsStreamDetails"]]:
        if json is not None and "sub_types" in json:
            return AuditLogsStreamDetails.from_json(json)

        return super().from_json(json)


@dataclass
class AuditLogsStreamDetails(JSONObject):
    """
    Details for streams with a ``type`` of ``audit_logs``.

    :param sub_types: Optional selection of ``management_events``,
        ``login_events``, and ``data_events`` subtypes. When creating a stream,
        omitting this field or providing an empty list lets the API select
        ``management_events`` and ``login_events``. When updating a stream, a
        non-empty list replaces the selection; omitting this field or providing
        an empty list preserves it. The API returns subtypes in alphabetical
        order. Selecting a disabled subtype returns HTTP 400, unless the stream
        already uses that subtype.
    :type sub_types: Optional[List[str]]
    """

    sub_types: Optional[List[str]] = None


@dataclass
class LogsStreamDestination(JSONObject):
    """
    Represents a destination attached to a LogsStream.
    """

    id: int = 0
    label: str = ""
    type: Optional[LogsDestinationType] = None
    details: Optional[LogsDestinationDetailsBase] = None

    @classmethod
    def from_json(
        cls, json: Dict[str, Any]
    ) -> Optional["LogsStreamDestination"]:
        if json is None:
            return None

        obj = super().from_json(json)

        if obj and json.get("type"):
            obj.details = LogsDestinationDetailsBase.load_by_type(
                json["type"], json.get("details")
            )

        return obj


class LogsStreamHistory(Base):
    """
    Represents a read-only historical snapshot of a logs stream.

    API documentation: https://techdocs.akamai.com/linode-api/reference/get-stream-history
    """

    properties = {
        "created": Property(is_datetime=True),
        "created_by": Property(),
        "destinations": Property(json_object=LogsStreamDestination),
        "details": Property(json_object=LogsStreamDetails),
        "id": Property(identifier=True),
        "label": Property(),
        "status": Property(),
        "type": Property(),
        "updated": Property(is_datetime=True),
        "updated_by": Property(),
        "version": Property(),
    }


class LogsStream(Base):
    """
    Represents a logs stream object.

    API documentation: https://techdocs.akamai.com/linode-api/reference/get-stream
    """

    api_endpoint = "/monitor/streams/{id}"

    properties = {
        "created": Property(is_datetime=True),
        "created_by": Property(),
        "destinations": Property(json_object=LogsStreamDestination),
        "details": Property(mutable=True, json_object=LogsStreamDetails),
        "id": Property(identifier=True),
        "label": Property(mutable=True),
        "status": Property(mutable=True),
        "type": Property(),
        "updated": Property(is_datetime=True),
        "updated_by": Property(),
        "version": Property(),
    }

    def update_destinations(self, destinations: List[int]):
        """
        Updates the sync points that receive logs data for this stream.
        Replaces existing destinations with the provided list.

        :param destinations: A list of destination IDs.
                            At the moment only single destination per stream is supported.
                            Passing more than one element in the list will result in an error from the API.
        :type destinations: list[int]

        :returns: True if the update was successful.
        :rtype: bool
        """
        if not destinations:
            raise ValueError("A destination id must be provided.")
        payload = {"destinations": destinations}

        # The Linode API PUT request expects the flat list of IDs
        result = self._client.put(
            self.api_endpoint.format(id=self.id), data=payload
        )
        self._populate(result)

        return True

    @property
    def history(self):
        """
        Retrieves the version history for this LogsStream.

        API documentation: https://techdocs.akamai.com/linode-api/reference/get-stream-history
        """

        return self._client._get_objects(
            "{}/history".format(LogsStream.api_endpoint.format(id=self.id)),
            LogsStreamHistory,
        )


@dataclass
class LogsStreamQuota(JSONObject):
    """
    Represents a quota definition for logs streams.
    """

    quota_id: str = ""
    quota_name: str = ""
    quota_limit: int = 0
    quota_type: str = ""
    description: str = ""
