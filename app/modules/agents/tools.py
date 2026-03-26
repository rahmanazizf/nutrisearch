from tavily import TavilyClient
from dotenv import load_dotenv
import os
from agents import function_tool
import json
from app.core.setting import setting

load_dotenv()

@function_tool
def search_web(query):
    tavily = TavilyClient(api_key=setting.TAVILY_API_KEY)
    return tavily.search(query)

@function_tool
def hitung_kalori(kalori_makanan: float, kebutuhan_harian: float = 2000) -> str:
    persentase = round((kalori_makanan / kebutuhan_harian) * 100, 2)
    sisa = round(kebutuhan_harian - kalori_makanan, 2)
    status = ""

    if persentase <= 20:
        status = "🟢 Rendah kalori"
    elif persentase <= 50:
        status = "🟡 Cukup"
    elif persentase <= 75:
        status = "🟠 Tinggi kalori"
    else:
        status = "🔴 Sangat tinggi kalori"

    return json.dumps({
        "kalori_makanan": f"{kalori_makanan} kkal",
        "kebutuhan_harian": f"{kebutuhan_harian} kkal",
        "persentase_harian": f"{persentase}%",
        "sisa_kalori": f"{sisa} kkal",
        "status": status
    }, ensure_ascii=False)