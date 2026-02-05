from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import os
import requests


class NotificacionPush(BaseModel):
    """Un mensaje que será enviado al usuario"""
    mensaje: str = Field(..., description="El mensaje que será enviado al usuario.")

class HerramientaNotificacionPush(BaseTool):
    name: str = "Enviar una notificación push"
    description: str = (
        "Esta herramienta se utiliza para enviar una notificación push al usuario."
    )
    args_schema: Type[BaseModel] = NotificacionPush

    def _run(self, mensaje: str) -> str:
        pushover_user = os.getenv("PUSHOVER_USER")
        pushover_token = os.getenv("PUSHOVER_TOKEN")
        pushover_url = os.getenv("PUSHOVER_URL")
        print(f"Push: {mensaje}")
        payload = {"user": pushover_user, "token": pushover_token, "message": mensaje}
        requests.post(pushover_url, data=payload)
        return '{"notificacion": "ok"}'
