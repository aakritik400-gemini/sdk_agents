import logging
from app.agents.math_agent import math_agent


logger = logging.getLogger(__name__)


def both_agent(question):

    logger.info("both agent received question")

    result = math_agent(question)

    if result:
        logger.info("math_agent handled the query")
        return result

    
    logger.info("No local agent could answer the query")

    return None