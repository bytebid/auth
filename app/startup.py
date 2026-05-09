from contextlib import asynccontextmanager
import logging
from app.common.databases.redis.store import initClient as initRedisClient
from app.common.utils.logger import setupLogging
from app.common.config.store import initClient as initConfigClient

from fastapi import FastAPI

from dotenv import load_dotenv

logger = logging.getLogger("main")

@asynccontextmanager
async def lifespan(app : FastAPI):
    setupLogging()
    logger.info("SET UP LOGGING")

    load_dotenv()
    logger.info("LOADED ENV")

    logger.debug("INITIALIZING CONFIG")
    initConfigClient()
    logger.info("SET UP CONFIG")

    logger.debug("INITIALIZING REDIS")
    await initRedisClient()
    logger.info("SET UP REDIS")

    yield