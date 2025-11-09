from lexicon.lexicon import LEXICON_RU
import logging

logger = logging.getLogger(__name__)

def check_timezone(timezone:str) -> str:
    try:
        tz = int(timezone.lower().split()[0].replace('utc',''))

        if -12 <= tz <= 14:
            logger.info(f'Установлен часовой пояс {timezone.split()[0]}')
            return str(LEXICON_RU['correct_UTC'])
        else:
            logger.info(LEXICON_RU['wrong_UTC'])
            raise Exception
    except:
        return str(LEXICON_RU['wrong_UTC'])


