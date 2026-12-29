import xml.etree.ElementTree as ET
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def search_all_groups():

    tree = ET.parse('groups.xml')
    root = tree.getroot()

    for group in root.findall('group'):

        number = group.find('number')
        timing_exbytes = group.find('timingExbytes')

        if timing_exbytes is not None:

            incoming = timing_exbytes.find('incoming')

            if incoming is not None:
                logger.info(
                    'Group %s, incoming: %s',
                    number.text,
                    incoming.text
                )
            else:
                logger.info(
                    'Group %s: incoming не знайдено',
                    number.text
                )

        else:
            logger.info(
                'Group %s: timingExbytes не знайдено',
                number.text
            )


search_all_groups()

