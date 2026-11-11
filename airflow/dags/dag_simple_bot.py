from __future__ import annotations

from datetime import datetime

from airflow.decorators import dag, task

from services.portfolio_service import PortfolioService
from services.user_service import UserService


@dag(
    dag_id="pipeline_bobts",
    schedule="* * * * *",
    start_date=datetime(2026, 11, 11),
    catchup=False,
    tags=["bots"],
    doc_md="Pipeline for executing market orders for simple bots.",
)
def pipeline() -> None:

    @task
    def get_clients() -> list[dict]:
        """Fetches all users from the database."""
        user_service = UserService()
        db_users = user_service.get_all_users()
        return db_users

    @task
    def get_portoflios(db_users: list[dict]) -> list[dict]:
        """Fetches all portfolios for each user."""
        portfolio_service = PortfolioService()
        portfolios = {}
        for user in db_users:
            user_portfolios = portfolio_service.get_client_portfolios(user["id"])
            portfolios[user["id"]] = user_portfolios
        return portfolios

    @task
    def load_simple_bots():
        return 0

    @task
    def excute_market_orders():
        return 0

    get_clients() >> get_portoflios() >> load_simple_bots() >> excute_market_orders()


pipeline_dag = pipeline()

