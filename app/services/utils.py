import re
import logging
from typing import Optional, List

logger = logging.getLogger(__name__)



def normalize_phone(raw: Optional[str]) -> Optional[str]:
    """Приводит телефон к стандартному формату:
    - Мобильные: +7XXXXXXXXXX (11 цифр после +7)
    - Городские: XXX-XX-XX (7 цифр)
    """
    if not raw:
        return None

    # Удаляем все нецифровые символы
    digits = re.sub(r'\D', '', raw)

    # Если цифр нет
    if not digits:
        return None

    # Городской номер (7 цифр)
    if len(digits) == 7:
        return f"{digits[:3]}-{digits[3:5]}-{digits[5:7]}"

    # Мобильный номер
    if len(digits) == 10:
        digits = '7' + digits
    elif len(digits) == 11:
        if digits[0] == '8':
            digits = '7' + digits[1:]
        elif digits[0] != '7':
            return None
    else:
        return None

    if len(digits) == 11 and digits[0] == '7':
        return f"+{digits}"

    return None


