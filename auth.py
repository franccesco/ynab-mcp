"""Shared authentication helpers for YNAB API."""

import os

import ynab


def get_api_configuration() -> ynab.Configuration:
    """Get YNAB API configuration with access token from environment.

    Returns:
        ynab.Configuration: Configured YNAB API configuration object.

    Raises:
        ValueError: If YNAB_ACCESS_TOKEN environment variable is not set.

    """
    access_token = os.environ.get("YNAB_ACCESS_TOKEN")
    if not access_token:
        msg = "YNAB_ACCESS_TOKEN environment variable is not set"
        raise ValueError(msg)

    return ynab.Configuration(access_token=access_token)


def get_api_client(configuration: ynab.Configuration) -> ynab.ApiClient:
    """Get YNAB API client with the provided configuration.

    Args:
        configuration: YNAB API configuration object.

    Returns:
        ynab.ApiClient: Configured API client (use as context manager).

    """
    return ynab.ApiClient(configuration)
