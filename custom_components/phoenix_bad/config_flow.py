"""Config flow and options flow for Phönix-Bad Ottobrunn."""

from __future__ import annotations

from typing import Any

import homeassistant.helpers.config_validation as cv
import voluptuous as vol

from .config_flow_base import (
    BaseConfigFlow,
    BaseOptionsFlow,
    build_number_selector,
)
from .const import DOMAIN

CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)


class PhoenixBadConfigFlow(BaseConfigFlow, domain=DOMAIN):  # type: ignore
    """Handle a config flow for Phönix Bad."""

    VERSION = 1

    async def async_step_user(self, user_input: Any = None) -> Any:
        """Handle the initial step."""
        if self._async_current_entries():
            return self.async_abort(reason="already_configured")

        if user_input is not None:
            return await self.async_finish_with_privacy(title="Phönix Bad", data={})

        return self.async_show_start_screen()

    async def async_step_reconfigure(self, user_input: Any = None) -> Any:
        """Allow reconfiguring scan interval."""
        if user_input is not None:
            return await self.async_reconfigure_entry(user_input)
        return self.async_show_form(
            step_id="reconfigure",
            data_schema=vol.Schema(
                {
                    vol.Optional("scan_interval", default=5): build_number_selector(
                        1, 60, unit="min"
                    )
                }
            ),
        )

    async def async_step_import(self, user_input: Any = None) -> Any:
        """Handle the import step."""
        return self.async_create_entry(title="Phoenix Bad", data=user_input or {})

    @staticmethod
    def async_get_options_flow(config_entry: Any) -> BaseOptionsFlow:
        """Return options flow."""
        return PhoenixBadOptionsFlow()


class PhoenixBadOptionsFlow(BaseOptionsFlow):
    """Options flow for Phönix-Bad Ottobrunn."""

    async def async_step_init(self, user_input: Any = None) -> Any:
        """Manage polling interval options."""
        if user_input is not None:
            return self.async_save_options(user_input)
        return self.async_show_form(
            step_id="init",
            data_schema=vol.Schema(
                {
                    vol.Optional(
                        "scan_interval",
                        default=int(self.get_option("scan_interval", 5)),
                    ): build_number_selector(1, 60, unit="min")
                }
            ),
        )
