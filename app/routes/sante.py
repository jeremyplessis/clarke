"""Endpoint de santé, non authentifié (supervision, healthcheck Docker)."""

from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.dependances import session_bdd
from app.version import version

routeur = APIRouter(tags=["santé"])


@routeur.get("/health")
def sante(session: Session = Depends(session_bdd)) -> dict:
    session.execute(text("SELECT 1"))
    return {"status": "ok", "version": version()}
