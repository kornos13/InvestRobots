from __future__ import annotations

from airflow.decorators import dag, task
from datetime import datetime

from services.bot_service import BotService
from services.portfolio_service import PortfolioService
from services.trading_service import TradingService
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
        user_service = UserService()
        db_users = user_service.get_all_users()
        return db_users

    @task
    def get_portoflios():
        return 0

    @task
    def load_simple_bots():
        return 0

    @task
    def excute_market_orders():
        return 0

    get_clients() >> get_portoflios() >> load_simple_bots() >> excute_market_orders()


pipeline_dag = pipeline()
