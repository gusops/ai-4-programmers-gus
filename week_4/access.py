from langsmith import Client
from langsmith.utils import LangSmithError

from common.runtime import ActivityError, required, timed


def checked_client():
    client = Client(api_key=required("LANGSMITH_API_KEY"))
    try:
        with timed("LangSmith access check"):
            list(client.list_projects(limit=1))
    except LangSmithError as error:
        if "403" in str(error) or "401" in str(error):
            raise ActivityError(
                "LangSmith denied access. Check the API key, workspace permissions "
                "and regional endpoint in .env before retrying."
            ) from error
        raise ActivityError("Could not connect to LangSmith. Check network and endpoint.") from error
    return client
