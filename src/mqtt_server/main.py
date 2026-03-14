import asyncio
import logging
import signal
import sys

from amqtt.broker import Broker

from mqtt_server.config import BROKER_HOST, BROKER_PORT, LOG_LEVEL, build_broker_config


def setup_logging() -> None:
    logging.basicConfig(
        level=getattr(logging, LOG_LEVEL.upper(), logging.INFO),
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


async def run_broker() -> None:
    config = build_broker_config()
    broker = Broker(config)

    loop = asyncio.get_running_loop()
    stop_event = asyncio.Event()

    def _handle_signal() -> None:
        logging.getLogger(__name__).info("Shutdown signal received.")
        stop_event.set()

    for sig in (signal.SIGINT, signal.SIGTERM):
        loop.add_signal_handler(sig, _handle_signal)

    await broker.start()
    logging.getLogger(__name__).info(
        "MQTT broker started — TCP %s:%d", BROKER_HOST, BROKER_PORT
    )

    await stop_event.wait()

    logging.getLogger(__name__).info("Shutting down broker...")
    await broker.shutdown()


def main() -> None:
    setup_logging()
    try:
        asyncio.run(run_broker())
    except KeyboardInterrupt:
        pass
    sys.exit(0)


if __name__ == "__main__":
    main()
