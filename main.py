#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Impor library standar
import json
import random
import time
from typing import ClassVar, NoReturn, Any, Union, List, Dict
# Impor modul pihak ketiga
import telebot
import phonenumbers
import countryflag
# Impor modul aplikasi lokal
from src import utils
from src.utils import User
from src.vneng import VNEngine
# Inisialisasi token bot
bot: ClassVar[Any] = telebot.TeleBot(utils.get_token())
print(f"\33[1;36m::\33[m Bot berjalan dengan ID: {bot.get_me().id}")
@bot.message_handler(commands=["start", "restart"])
def start_command_handler(message: ClassVar[Any]) -> NoReturn:
    """
    Fungsi untuk menangani perintah start pada bot
    Menampilkan pesan sambutan kepada pengguna
    Parameter:
        message (typing.ClassVar[Any]): Objek pesan yang masuk
    Kembalian:
        None (typing.NoReturn)
    """
    # Ambil data pengguna
    user: ClassVar[Union[str, int]] = User(message.from_user)
    # Kirim pesan sambutan
    bot.send_chat_action(chat_id=message.chat.id, action="typing")
    bot.reply_to(
        message=message,
        text=(
            f"Halo {user.pn}\n"
            "Selamat datang di Bot Nomor Virtual\n\n"
            "Kirim /help untuk mendapatkan pesan bantuan\n"
            "Kirim /number untuk mendapatkan nomor virtual"
        )
    )
@bot.message_handler(commands=["help", "usage"])
def help_command_handler(message: ClassVar[Any]) -> NoReturn:
    """
    Fungsi untuk menangani perintah help pada bot
    Menampilkan pesan bantuan kepada pengguna
    Parameter:
        message (typing.ClassVar[Any]): Objek pesan yang masuk
    Kembalian:
        None (typing.NoReturn)
    """
    # Ambil data pengguna
    user: ClassVar[Union[str, int]] = User(message.from_user)
    # Kirim pesan bantuan
    bot.send_chat_action(chat_id=message.chat.id, action="typing")
    bot.reply_to(
        message=message,
        text=(
           "·ᴥ· Bot Nomor Virtual\n\n"
           "Bot ini menggunakan API dari server dan mengambil "
           "nomor yang sedang online dan aktif.\n"
           "Yang perlu kamu lakukan hanyalah mengirim beberapa perintah ke bot dan ia akan "
           "menemukan nomor acak untukmu.\n\n══════════════\n"
           "★ Untuk mendapatkan nomor baru, cukup kirim perintah /number "
           "atau gunakan tombol inline (Perbarui) untuk memperbarui nomormu.\n\n"
           "★ Untuk melihat pesan masuk gunakan tombol inline (Kotak Masuk). Ini akan menampilkan "
           "5 pesan terakhir.\n\n"
           "★ Kamu juga bisa memeriksa profil Telegram nomor tersebut menggunakan tombol inline "
           "(periksa profil nomor telepon)\n══════════════\n\n"
           "Itulah semua yang perlu kamu ketahui tentang bot ini!"
        )
    )
@bot.message_handler(commands=["number"])
def number_command_handler(message: ClassVar[Any]) -> NoReturn:
    """
    Fungsi untuk menangani perintah number pada bot
    Mencari dan mengirim nomor virtual baru kepada pengguna
    Parameter:
        message (typing.ClassVar[Any]): Objek pesan yang masuk
    Kembalian:
        None (typing.NoReturn)
    """
    # Kirim prompt tunggu
    bot.send_chat_action(chat_id=message.chat.id, action="typing")
    prompt: ClassVar[Any] = bot.reply_to(
        message=message,
        text=(
            "Sedang mencari nomor acak untukmu...\n\n"
            "Mengambil negara yang online:"
        ),
    )
    # Inisialisasi mesin Nomor Virtual
    engine: ClassVar[Any] = VNEngine()
    # Ambil daftar negara dan acak urutannya
    countries: List[Dict[str, str]] = engine.get_online_countries()
    random.shuffle(countries)
    # Perbarui prompt berdasarkan status saat ini
    bot.edit_message_text(
        chat_id=message.chat.id,
        message_id=prompt.message_id,
        text=(
            "Sedang mencari nomor acak untukmu...\n\n"
            "Mengambil negara yang online:\n"
            f"Ditemukan {len(countries)} negara\n\n"
            "Memeriksa nomor aktif:\n"
        ),
    )
    # Cari nomor yang online dan aktif
    for country in countries:
        # Ambil nomor-nomor di negara tersebut
        numbers: List[Dict[str, str]] = engine.get_country_numbers(
            country=country['name']
        )
        
        # Format nama negara
        country_name: str = country["name"].replace("_", " ").title()
    
        # Periksa nomor untuk negara tersebut dan temukan yang pertama valid
        for number in numbers:
            # Urai nomor untuk menemukan detailnya
            parsed_number: ClassVar[Union[str, int]] = phonenumbers.parse(
                number=f"+{number[1]}"
            )
            # Format nomor agar mudah dibaca pengguna
            formatted_number: str = phonenumbers.format_number(
                numobj=parsed_number,
                num_format=phonenumbers.PhoneNumberFormat.NATIONAL
            )
            # Temukan emoji bendera untuk nomor tersebut
            flag: str = countryflag.getflag(
                [
                    phonenumbers.region_code_for_country_code(
                        country_code=parsed_number.country_code
                    )
                ]
            )
            # Perbarui prompt berdasarkan status saat ini
            bot.edit_message_text(
                chat_id=message.chat.id,
                message_id=prompt.message_id,
                text=(
                    "nomor acak untukmu...\n\n"
                    "Mengambil negara yang online:\n"
                    f"Ditemukan {len(countries)} negara\n\n"
                    "Memeriksa nomor aktif:\n"
                    f"Mencoba {flag} {country_name}"
                ),
            )
            # Periksa apakah nomor valid dan kotak masuknya aktif
            if engine.get_number_inbox(country['name'], number[1]):
                # Buat markup keyboard untuk nomor
                Markup: ClassVar[Any] = telebot.util.quick_markup(
                    {
                        "Kotak Masuk": {
                            "callback_data": f"msg&{country['name']}&{number[1]}"
                        },
                        "Perbarui": {
                            "callback_data": f"new_phone_number"
                        },
                        "Periksa profil nomor telepon": {
                            "url": f"tg://resolve?phone=+{number[1]}"
                        }
                    }, 
                    row_width=2
                )
                
                # Perbarui prompt berdasarkan status saat ini
                bot.edit_message_text(
                    chat_id=message.chat.id,
                    message_id=prompt.message_id,
                    text=(
                        "Sedang mencari nomor acak untukmu...\n\n"
                        "Mengambil negara yang online:\n"
                        f"Ditemukan {len(countries)} negara\n\n"
                        "Memeriksa nomor aktif:\n"
                        f"Mencoba {country_name} ({formatted_number})\n\n"
                        f"Ini nomormu: +{number[1]}\n\n"
                        f"Pembaruan Terakhir: {number[0]}"
                    ),
                    reply_markup=Markup
                )
                # Kembalikan fungsi
                return 1
    
    # Kirim pesan gagal saat tidak ada nomor yang ditemukan
    else:
        # Perbarui prompt berdasarkan status saat ini
        bot.edit_message_text(
            chat_id=message.chat.id,
            message_id=prompt.message_id,
            text=(
                    "Sedang mencari nomor acak untukmu...\n\n"
                    "Mengambil negara yang online:\n"
                    f"Ditemukan {len(countries)} negara\n\n"
                    "Memeriksa nomor aktif:\n"
                    f"Tidak ada nomor yang online saat ini!"
                ),
        )
        # Kembalikan fungsi
        return 0
@bot.callback_query_handler(func=lambda x:x.data.startswith("msg"))
def number_inbox_handler(call: ClassVar[Any]) -> NoReturn:
    """
    Handler callback query untuk menangani pesan kotak masuk
    Mengirim 5 pesan terakhir di kotak masuk nomor
    Parameter:
        call (typing.ClassVar[Any]): Objek panggilan yang masuk
    Kembalian:
        None (typing.NoReturn)
    """
    # Inisialisasi mesin Nomor Virtual
    engine: ClassVar[Any] = VNEngine()
    # Ambil nama negara dan nomor dari data panggilan
    country: str
    number: str
    _, country, number = call.data.split("&")
    # Ambil semua pesan dan pilih 5 yang terakhir
    messages: List[Dict[str, str]] = engine.get_number_inbox(
        country=country, 
        number=number
    )[:5]
    # Kirim pesan ke pengguna
    for message in messages:
        for key, value in message.items():
            bot.send_message(
                chat_id=call.message.chat.id,
                reply_to_message_id=call.message.message_id,
                text=(
                    f"🕐 Waktu: {key}\n\n"
                    f"{value.split('received from server')[0]}"
                )
            )
    # Jawab callback query
    bot.answer_callback_query(
        callback_query_id=call.id,
        text=(
            "Ini 5 pesan terakhirmu\n\n"
            "Jika pesanmu belum muncul, coba lagi setelah 1 menit!"
        ),
        show_alert=True
    )
@bot.callback_query_handler(func=lambda x:x.data == "new_phone_number")
def new_number_handler(call):
    """
    Handler callback query untuk memperbarui nomor
    Mencari nomor telepon baru dan memperbarui pesan
    Parameter:
        call (typing.ClassVar[Any]): Objek panggilan yang masuk
    Kembalian:
        None (typing.NoReturn)
    """
    # Ambil chat id dan message id dari objek panggilan
    chat_id = call.message.chat.id
    message_id = call.message.message_id
    # Edit pesan berdasarkan status saat ini
    bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=(
            "Sedang mencari nomor acak untukmu...\n\n"
            "Mengambil negara yang online:"
        ),
    )
    # Inisialisasi mesin Nomor Virtual
    engine: ClassVar[Any] = VNEngine()
    # Ambil daftar negara dan acak urutannya
    countries: List[Dict[str, str]] = engine.get_online_countries()
    random.shuffle(countries)
    # Perbarui prompt berdasarkan status saat ini
    bot.edit_message_text(
        chat_id=chat_id,
        message_id=message_id,
        text=(
            "Sedang mencari nomor acak untukmu...\n\n"
            "Mengambil negara yang online:\n"
            f"Ditemukan {len(countries)} negara\n\n"
            "Memeriksa nomor aktif:\n"
        ),
    )
    # Cari nomor yang online dan aktif
    for country in countries:
        # Ambil nomor-nomor di negara tersebut
        numbers: List[Dict[str, str]] = engine.get_country_numbers(
            country=country['name']
        )
        
        # Format nama negara
        country_name: str = country["name"].replace("_", " ").title()
    
        # Periksa nomor untuk negara tersebut dan temukan yang pertama valid
        for number in numbers:
            # Urai nomor untuk menemukan detailnya
            parsed_number: ClassVar[Union[str, int]] = phonenumbers.parse(
                number=f"+{number[1]}"
            )
            # Format nomor agar mudah dibaca pengguna
            formatted_number: str = phonenumbers.format_number(
                numobj=parsed_number,
                num_format=phonenumbers.PhoneNumberFormat.NATIONAL
            )
            # Temukan emoji bendera untuk nomor tersebut
            flag: str = countryflag.getflag(
                [
                    phonenumbers.region_code_for_country_code(
                        country_code=parsed_number.country_code
                    )
                ]
            )
            # Perbarui prompt berdasarkan status saat ini
            bot.edit_message_text(
                chat_id=chat_id,
                message_id=message_id,
                text=(
                    "Nomor acak untukmu...\n\n"
                    "Mengambil negara yang online:\n"
                    f"Ditemukan {len(countries)} negara\n\n"
                    "Memeriksa nomor aktif:\n"
                    f"Mencoba {flag} {country_name}"
                ),
            )
            # Periksa apakah nomor valid dan kotak masuknya aktif
            if engine.get_number_inbox(country['name'], number[1]):
                # Buat markup keyboard untuk nomor
                Markup: ClassVar[Any] = telebot.util.quick_markup(
                    {
                        "Kotak Masuk": {
                            "callback_data": f"msg&{country['name']}&{number[1]}"
                        },
                        "Perbarui": {
                            "callback_data": f"new_phone_number"
                        },
                        "Periksa profil nomor telepon": {
                            "url": f"tg://resolve?phone=+{number[1]}"
                        }
                    }, 
                    row_width=2
                )
                
                # Perbarui prompt berdasarkan status saat ini
                bot.edit_message_text(
                    chat_id=chat_id,
                    message_id=message_id,
                    text=(
                        "Nomor acak untukmu...\n\n"
                        "Mengambil negara yang online:\n"
                        f"Ditemukan {len(countries)} negara\n\n"
                        "Memeriksa nomor aktif:\n"
                        f"Mencoba {country_name} ({formatted_number})\n\n"
                        f"Ini nomormu: +{number[1]}\n\n"
                        f"Pembaruan Terakhir: {number[0]}"
                    ),
                    reply_markup=Markup
                )
                # Jawab callback query
                bot.answer_callback_query(
                    callback_query_id=call.id,
                    text="Permintaanmu telah diperbarui",
                    show_alert=False
                )
                # Kembalikan fungsi
                return 1
    
    # Kirim pesan gagal saat tidak ada nomor yang ditemukan
    else:
        # Perbarui prompt berdasarkan status saat ini
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text=(
                    "Sedang mencari nomor acak untukmu...\n\n"
                    "Mengambil negara yang online:\n"
                    f"Ditemukan {len(countries)} negara\n\n"
                    "Memeriksa nomor aktif:\n"
                    f"Tidak ada nomor yang online saat ini!"
                ),
        )
        # Kembalikan fungsi
        return 0
# Jalankan bot dalam mode polling
if __name__ == '__main__':
    try:
        bot.infinity_polling(
            skip_pending=True
        )
    except KeyboardInterrupt:
        raise SystemExit("\n\33[1;31m::\33[m Dihentikan oleh pengguna")