#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Impor library standar
from typing import ClassVar, NoReturn, Any
class User:
    """
    Kelas User untuk mendapatkan detail pengguna dari objek From_User
    """
    def __init__(self, user_obj: ClassVar[Any]) -> NoReturn:
        """
        Metode awal untuk menginisialisasi data pengguna
        Parameter:
            user_obj (typing.ClassVar[Any]): Objek pengguna
        Kembalian:
            None (typing.NoReturn)
        """
        # Ambil data pengguna
        self.id: int = user_obj.id                  # ID Chat
        self.un: str = user_obj.username            # Nama pengguna
        self.fn: str = user_obj.first_name          # Nama depan
        self.ln: str = user_obj.last_name           # Nama belakang
        
    @property
    def pn(self) -> str:
        """
        Metode properti untuk mengembalikan nilai nama pengguna yang memungkinkan
        Kembalian:
            name (str): nama yang memungkinkan untuk pengguna
        """
        # Kembalikan nama
        return str(self.fn or self.ln or self.un or self.id)
        
def get_token() -> str:
    """
    Fungsi untuk mengembalikan token Bot dari file token
    Kembalian:
        token (str): Token Bot
    """
    # Buka dan baca token lalu kembalikan nilainya
    with open("src/token.txt") as file:
        return file.read().strip()