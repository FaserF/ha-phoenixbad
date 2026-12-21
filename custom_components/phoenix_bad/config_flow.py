"""Config flow for Phönix-Bad Ottobrunn."""

from __future__ import annotations

from typing import Any

import homeassistant.helpers.config_validation as cv

from .config_flow_base import BaseConfigFlow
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

        return self.async_show_form(step_id="user")

    async def async_step_import(self, user_input: Any = None) -> Any:
        """Handle the import step."""
        return self.async_create_entry(title="Phoenix Bad", data=user_input or {})
