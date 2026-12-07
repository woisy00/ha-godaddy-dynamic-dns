"""GoDaddy Dynamic DNS integration."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryError
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .api import DynamicDnsApi
from .const import (
    CONF_ADDITIONAL_RECORDS,
    CONF_CONFIG_SCHEMA_VERSION,
    CONF_GODADDY_API_URL,
    CONF_GODADDY_PAT,
    CONF_PUBLIC_IP_ENTITY,
    CONFIG_SCHEMA_FQDN_RECORDS,
    PLATFORMS,
)
from .coordinator import DynamicDnsCoordinator
from .helpers import format_config_records_for_display

type DynamicDnsConfigEntry = ConfigEntry[DynamicDnsCoordinator]


async def async_migrate_entry(
    hass: HomeAssistant, entry: ConfigEntry
) -> bool:
    """Migrate legacy configuration to FQDN records and entity-based IP lookup."""
    if (
        entry.data.get(CONF_CONFIG_SCHEMA_VERSION) == CONFIG_SCHEMA_FQDN_RECORDS
        and CONF_PUBLIC_IP_ENTITY in entry.data
        and CONF_GODADDY_PAT in entry.data
    ):
        return True

    records = format_config_records_for_display(
        entry.data.get("target_domain", ""),
        entry.data.get("primary_record_type", "A"),
        entry.data.get("primary_record_name", ""),
        entry.options.get(
            CONF_ADDITIONAL_RECORDS,
            entry.data.get(CONF_ADDITIONAL_RECORDS, ""),
        ),
    )
    data = dict(entry.data)
    for legacy_key in (
        "firewall_base_url",
        "firewall_ca_path",
        "firewall_username",
        "firewall_password",
        "firewall_interface",
        "verify_ssl",
        "username",
        "password",
        "api_key",
        "api_secret",
    ):
        data.pop(legacy_key, None)
    data[CONF_CONFIG_SCHEMA_VERSION] = CONFIG_SCHEMA_FQDN_RECORDS
    options = {
        **entry.options,
        CONF_ADDITIONAL_RECORDS: records,
    }
    hass.config_entries.async_update_entry(entry, data=data, options=options)
    return True


async def async_setup_entry(
    hass: HomeAssistant, entry: DynamicDnsConfigEntry
) -> bool:
    """Set up GoDaddy Dynamic DNS from a config entry."""
    if not entry.data.get(CONF_PUBLIC_IP_ENTITY):
        raise ConfigEntryError(
            "A public IP entity is required. Reconfigure the integration and select a sensor."
        )
    if not entry.data.get(CONF_GODADDY_PAT):
        raise ConfigEntryError(
            "A GoDaddy Personal Access Token is required. Reconfigure the integration."
        )
    api = DynamicDnsApi(
        async_get_clientsession(hass),
        godaddy_api_url=entry.data[CONF_GODADDY_API_URL],
        godaddy_pat=entry.data[CONF_GODADDY_PAT],
    )
    coordinator = DynamicDnsCoordinator(hass, entry, api)
    await coordinator.async_load_state()
    if coordinator.state.godaddy_api_available is None:
        coordinator.state.godaddy_api_available = True
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(
    hass: HomeAssistant, entry: DynamicDnsConfigEntry
) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
