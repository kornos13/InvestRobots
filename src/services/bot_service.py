"""bot service"""

import logging
import os

from db.bot import BotRepository

DATABASE_DIR = "database"
DB_FILE = os.path.join(DATABASE_DIR, "tradingplatform.db")

logger = logging.getLogger(__name__)


class BotService:
    """Business operations for trading bots."""

    def __init__(self, db_file: str = DB_FILE) -> None:
        """Initialize the bot repository."""
        self.bots = BotRepository(db_file)

    def create_bot(self, user_id: int, bot_name: str) -> bool:
        """Create a bot for a user."""
        self.bots.insert_bot(user_id, bot_name)
        logger.info("Bot %s created for id = %s", bot_name, user_id)
        return True

    def start_bot(self, bot_id: int) -> bool:
        """Start a bot."""
        self.bots.update_bot_status(bot_id, "running")
        logger.info("Bot %s started", bot_id)
        return True

    def stop_bot(self, bot_id: int) -> bool:
        """Stop a bot."""
        self.bots.update_bot_status(bot_id, "stopped")
        logger.info("Bot %s stopped", bot_id)
        return True
