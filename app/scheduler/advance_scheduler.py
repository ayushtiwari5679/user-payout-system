from apscheduler.schedulers.background import BackgroundScheduler

from app.services.advance_payout_service import AdvancePayoutService
from app.logger import logger

# Create Background Scheduler
scheduler = BackgroundScheduler()


def run_advance_payout():
    """
    This function is executed automatically
    by the scheduler after every interval.
    """

    logger.info("Running Advance Payout Scheduler...")

    try:
        result = AdvancePayoutService.process()

        logger.info(f"Scheduler Result: {result}")

    except Exception as e:
        logger.error(f"Scheduler Error: {str(e)}")


def start_scheduler():
    """
    Starts the scheduler only once.
    """

    if not scheduler.running:

        scheduler.add_job(
            func=run_advance_payout,
            trigger="interval",
            minutes=1,              # Run every 1 minute
            id="advance_payout_job",
            replace_existing=True
        )

        scheduler.start()

        logger.info("Advance Payout Scheduler Started Successfully.")