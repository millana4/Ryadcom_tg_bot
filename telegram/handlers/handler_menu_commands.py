from aiogram import F, Router
from aiogram.types import Message
import logging

from app.seatable_api.api_users import change_user_role
from app.services.fsm import state_manager, AppStates
from app.services.cache import clear_user_auth
from config import Config

logger = logging.getLogger(__name__)

# Создаем роутер
router = Router()


@router.message(F.text == "/support")
async def handle_support(message: Message):
    """Обрабатывает команду поддержки"""
    user_id = message.chat.id

    support_text = """
    <b>Поддержка</b>
Если у вас возникли проблемы с работой бота или есть вопросы, напишите администратору: @kit_it_company
    """

    await message.answer(support_text, parse_mode='HTML')
