"""Phoenix-Bad Ottobrunn integration."""

from __future__ import annotations

import logging
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .const import DOMAIN, PLATFORMS
from .coordinator import PhoenixBadCoordinator
from .frontend import async_setup_frontend
from .pii_migration import async_sanitize_entry_and_registry

_LOGGER = logging.getLogger(__name__)
CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)


async def async_setup(hass: HomeAssistant, config: dict) -> Any:  # pylint: disable=unused-argument
    """Set up Phönix-Bad integration."""
    _LOGGER.debug("Phönix-Bad integration setup called.")
    return True


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> Any:
    """Set up Phönix-Bad from a config entry."""
    await async_sanitize_entry_and_registry(hass, entry, "Phoenix-Bad")
    _LOGGER.debug("Setting up Phönix-Bad entry with entry_id: %s", entry.entry_id)

    session = async_get_clientsession(hass)
    coordinator = PhoenixBadCoordinator(hass, session)

    hass.data.setdefault(DOMAIN, {})
    hass.data[DOMAIN][entry.entry_id] = coordinator

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    entry.async_create_background_task(
        hass,
        coordinator.async_refresh(),
        f"{DOMAIN}_first_refresh_{entry.entry_id}",
    )
    show_sidebar = bool(entry.options.get("show_in_sidebar", False))
    entry.async_on_unload(
        await async_setup_frontend(hass, show_in_sidebar=show_sidebar)
    )
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> Any:
    """Unload Phönix-Bad config entry."""
    _LOGGER.debug("Unloading Phönix-Bad entry with entry_id: %s", entry.entry_id)

    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)

    if unload_ok:
        hass.data[DOMAIN].pop(entry.entry_id)
    return unload_ok
