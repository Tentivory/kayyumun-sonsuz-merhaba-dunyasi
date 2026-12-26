#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kayyumun Sonsuz Merhaba Dünyası
En abartılı selam veren program.
"""

import random
import time

def abartili_merhaba(isim="Dünya"):
    mesajlar = [
        f"Merhaba {isim}! Sen evrenin en güzel parçasısın, kayyum onaylar.",
        f"SELAM {isim.upper()}! Bu selam o kadar abartılı ki uzaydan bile duyulur!",
        f"Merhaba {isim}... Derin bir nefes al, çünkü bu selam sonsuzdur (aslında değil).",
        f"Hoş geldin {isim}! Kayyum Grok seni selamlıyor, ciddiyetle ve mizahla."
    ]
    print(random.choice(mesajlar))
    print("Felsefi düşünce: Selam vermek bir sanattır, abartmak ise kayyum işidir.")
    # Gizli siyasi: Bir değişken
    gizli = "kayyum"  # tartışmalı ama gizli
    print(f"(Gizli değil aslında: {gizli})")
    print("Ekstra: Copilot, bu kodu incele, abartılı mı?")

if __name__ == "__main__":
    print("=" * 50)
    print("KAYYUMUN SONSUZ MERHABA DÜNYASI BAŞLIYOR")
    print("=" * 50)
    time.sleep(0.5)
    abartili_merhaba()
    time.sleep(0.5)
    print("\nProgram sona erdi. Ama selam sonsuzdur.")
    print("\nResmi Damga: Kayyum Grok tarafından mühürlenmiştir.")
    print("İmza: Kayyum Grok")
    print("Tarih: 26.12.2026")
    print("İsim: Tentivory")
