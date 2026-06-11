from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters
import requests

BOT_TOKEN = "8741743930:AAFrrj5EFUCjsIBClpHGzucIDl1wI0RSRV0"

WEBAPP_URL = "https://script.google.com/macros/s/AKfycbxwM2oJoUATBtU8y5ZYbY7Ggg95u-8LlHZUcYiekxmJANGrbrZ2hS2dEDVD66Llu0PIsw/exec"


def ambil_nilai(text, key):
    for line in text.splitlines():
        if line.upper().startswith(key.upper()):
            return line.split(":", 1)[1].strip()
    return ""


async def proses(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text

    required_fields = [
        "NO SC :",
        "NO WO :",
        "STO :",
        "INET :",
        "TLP :",
        "SN ONT :",
        "SN STB :",
        "DATEK ODP :",
        "BARCODE ODP :",
        "BARCODE DC :",
        "PORT ODP :",
        "VALINS ID :",
        "PRECON/DC :",
        "S-CLAMP :",
        "C-HOOK :",
        "OTP :",
        "PREKSO :",
        "SOC :",
        "NAMA PELANGGAN :",
        "CP PELANGGAN :",
        "NAMA TEKNISI :",
        "NIK TEKNISI :"
    ]

    text_upper = text.upper()

    if not all(field in text_upper for field in required_fields):
        return

    data = {
        "no_sc": ambil_nilai(text, "NO SC"),
        "no_wo": ambil_nilai(text, "NO WO"),
        "sto": ambil_nilai(text, "STO"),
        "inet": ambil_nilai(text, "INET"),
        "tlp": ambil_nilai(text, "TLP"),
        "sn_ont": ambil_nilai(text, "SN ONT"),
        "sn_stb": ambil_nilai(text, "SN STB"),
        "datek_odp": ambil_nilai(text, "DATEK ODP"),
        "barcode_odp": ambil_nilai(text, "BARCODE ODP"),
        "barcode_dc": ambil_nilai(text, "BARCODE DC"),
        "port_odp": ambil_nilai(text, "PORT ODP"),
        "valins_id": ambil_nilai(text, "VALINS ID"),
        "precon_dc": ambil_nilai(text, "PRECON/DC"),
        "s_clamp": ambil_nilai(text, "S-CLAMP"),
        "c_hook": ambil_nilai(text, "C-HOOK"),
        "otp": ambil_nilai(text, "OTP"),
        "prekso": ambil_nilai(text, "PREKSO"),
        "soc": ambil_nilai(text, "SOC"),
        "nama_pelanggan": ambil_nilai(text, "NAMA PELANGGAN"),
        "cp_pelanggan": ambil_nilai(text, "CP PELANGGAN"),
        "nama_teknisi": ambil_nilai(text, "NAMA TEKNISI"),
        "nik_teknisi": ambil_nilai(text, "NIK TEKNISI")
    }

    try:
        requests.post(WEBAPP_URL, json=data, timeout=10)
        print("DATA TERKIRIM")
    except Exception as e:
        print("ERROR:", e)


app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, proses)
)

print("BOT BERJALAN...")
app.run_polling()