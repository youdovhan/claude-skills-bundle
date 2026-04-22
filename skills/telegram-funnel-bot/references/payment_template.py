import logging
from aiogram import Router, Bot, F
from aiogram.types import (
    CallbackQuery, LabeledPrice, PreCheckoutQuery, Message,
    InlineKeyboardMarkup, InlineKeyboardButton,
)
from bot.config import STARS_AMOUNT, CARD_DETAILS, ADMIN_CHAT_ID
from bot.db import get_user, mark_paid

log = logging.getLogger(__name__)
router = Router()


# --- Telegram Stars ---

@router.callback_query(F.data == "pay_stars")
async def pay_stars(callback: CallbackQuery, bot: Bot):
    await callback.answer()
    await bot.send_invoice(
        chat_id=callback.from_user.id,
        title="Подписка",  # ЗАМЕНИТЬ на название продукта
        description="Доступ к продукту",  # ЗАМЕНИТЬ на описание
        payload=f"club_{callback.from_user.id}",
        currency="XTR",
        prices=[LabeledPrice(label="Подписка", amount=STARS_AMOUNT)],
    )


@router.pre_checkout_query()
async def pre_checkout(query: PreCheckoutQuery):
    await query.answer(ok=True)


@router.message(F.successful_payment)
async def successful_payment(message: Message):
    await mark_paid(message.from_user.id, "stars")
    await message.answer("Оплата прошла! Добро пожаловать.")
    log.info("Stars payment from %s", message.from_user.id)


# --- Оплата картой ---

@router.callback_query(F.data == "pay_card")
async def pay_card(callback: CallbackQuery):
    await callback.answer()
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Оплатил", callback_data=f"card_paid_{callback.from_user.id}")]
    ])
    await callback.message.answer(
        f"Реквизиты для оплаты:\n\n{CARD_DETAILS}\n\nПосле перевода нажми кнопку ниже.",
        reply_markup=kb,
    )


@router.callback_query(F.data.startswith("card_paid_"))
async def card_paid_user(callback: CallbackQuery, bot: Bot):
    await callback.answer("Запрос отправлен администратору. Ожидай подтверждения.")
    user_id = int(callback.data.split("_")[-1])
    user = await get_user(user_id)
    name = user["first_name"] or user["username"] or str(user_id) if user else str(user_id)

    if not ADMIN_CHAT_ID:
        log.error("ADMIN_CHAT_ID not set")
        return

    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Подтвердить оплату", callback_data=f"admin_confirm_{user_id}")]
    ])
    await bot.send_message(
        ADMIN_CHAT_ID,
        f"Запрос на оплату картой\n\nПользователь: {name} (ID: {user_id})\nСтатус: ожидает подтверждения",
        reply_markup=kb,
    )


# --- Подтверждение админом ---

@router.callback_query(F.data.startswith("admin_confirm_"))
async def admin_confirm(callback: CallbackQuery, bot: Bot):
    user_id = int(callback.data.split("_")[-1])
    await mark_paid(user_id, "card")
    await callback.answer("Оплата подтверждена!")
    await callback.message.edit_text(callback.message.text + "\n\nОплата подтверждена.")
    await bot.send_message(user_id, "Оплата подтверждена! Добро пожаловать.")
    log.info("Admin confirmed card payment for %s", user_id)
