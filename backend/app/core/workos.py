from workos import WorkOSClient
from app.core.config import settings

client = WorkOSClient(
    api_key=settings.WORKOS_API_KEY,
    client_id=settings.WORKOS_CLIENT_ID
)
