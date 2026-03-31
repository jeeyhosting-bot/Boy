#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Impor library standar
from typing import ClassVar, NoReturn, List, Dict, Any
# Impor modul pihak ketiga
import requests
class VNEngine:
    """
    Mesin Nomor Virtual
    """
    def __init__(self) -> NoReturn:
        """
        Metode awal untuk menginisialisasi variabel mesin
        Kembalian:
            None (typing.NoReturn)
        """
        # Tetapkan URL dan Endpoint awal
        self.lang: str = "?lang=en"
        self.base: str = "https://onlinesim.io/"
        self.endpoint: str = "api/v1/free_numbers_content/"
        self.country_url: str = f"{self.base}{self.endpoint}countries"
    def get_online_countries(self) -> List[Dict[str, str]]:
        """
        Metode untuk mendapatkan detail tentang negara yang tersedia
        Kembalian:
            countries (list): Negara yang sedang online
        """
        # Kirim permintaan ke endpoint API
        response: ClassVar[Any] = requests.get(url=self.country_url).json()
        # Proses negara dan filter berdasarkan statusnya
        if response["response"] == "1":
            all_countries: List[Dict[str, str]] = response["counties"]
        # Filter nomor berdasarkan status online-nya
        online_countries: List[Dict[str, str]] = list(
            filter(lambda x:x["online"] == True , all_countries)
        )
        # Kembalikan data
        return online_countries
    def get_country_numbers(self, country: str) -> List[Dict[str, str]]:
        """
        Metode untuk mendapatkan nomor dari negara tertentu seperti Rusia
        Parameter:
            country (str): nama negara, contoh: Russia, Spain
        Kembalian:
            numbers (list): Daftar nomor yang tersedia untuk negara tersebut
        """
        # Tetapkan URL endpoint
        numbers_url: str = f"{self.country_url}/{country}{self.lang}"
        # Kirim permintaan dan ambil nomor
        response: ClassVar[Any] = requests.get(url=numbers_url).json()
        # Proses nomor dan ekstrak kode nomor dari data
        if response["response"] == "1":
            numbers: List[Dict[str, str]] = list(
                map(lambda x:(x["data_humans"], x["full_number"]), response["numbers"])
            )
            # Kembalikan data
            return numbers
        else:
            return False
    def get_number_inbox(self, country: str, number: str) -> Dict[str, str]:
        """
        Metode untuk mendapatkan pesan kotak masuk dari nomor tertentu
        Parameter:
            country (str): nama negara, contoh: Russia, Spain
            number (str): kode nomor untuk negara tersebut
        Kembalian:
            detail (list): Daftar pesan di kotak masuk nomor tersebut
        """
        # Tetapkan URL endpoint
        number_detail_url: str = f"{self.country_url}/{country}/{number}{self.lang}"
        # Minta endpoint dan ambil data
        response: ClassVar[Any] = requests.get(url=number_detail_url).json()
        # Proses data dan ekstrak detailnya
        if response["response"] == "1" and response["online"]:
            # Ambil pesan kotak masuk
            messages: List[Dict[str, str]] = list(
                map(lambda x:{x["data_humans"]: x["text"]} , response["messages"]["data"])
            )
            # Kembalikan data
            return messages
        else:
            return False