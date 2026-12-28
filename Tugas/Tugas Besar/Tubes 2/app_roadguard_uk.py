"""
RoadGuard UK — Platform Analisis Risiko Keparahan Kecelakaan Jalan Raya Inggris
(UK Road Safety STATS19 2025).

Jalankan lokal:
    .venv\\Scripts\\python.exe -m streamlit run "Tugas/Tugas Besar/Tubes 2/app_roadguard_uk.py"
"""

from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import folium
import joblib
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import requests
import streamlit as st
from streamlit_folium import st_folium

# ==============================================================================
# KONFIGURASI & KONSTANTA
# ==============================================================================
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model_terbaik" / "roadguard_best_model.joblib"
SPATIAL_PATH = BASE_DIR / "model_terbaik" / "spatial_index.joblib"
TEST_SAMPLE_PATH = BASE_DIR / "model_terbaik" / "test_sample_2025.csv"
IMG_DIR = BASE_DIR / "output_grafik"
EARTH_RADIUS_KM = 6371.0

st.set_page_config(
    page_title="RoadGuard UK — Analisis Risiko Jalan Raya",
    layout="wide",
    initial_sidebar_state="expanded",
)

ROAD_TYPE_LABELS = {
    1: "Roundabout (Bundaran)",
    2: "One-Way Street (Satu Arah)",
    3: "Dual Carriageway (Dua Jalur)",
    6: "Single Carriageway (Satu Jalur)",
    7: "Slip Road (Akses Tol)",
    9: "Tidak Diketahui",
}
FIRST_ROAD_CLASS_LABELS = {
    1: "Motorway (M)",
    2: "A(M)",
    3: "A-Road (Utama)",
    4: "B-Road (Menengah)",
    5: "C-Road (Sekunder)",
    6: "Unclassified (Lokal)",
}
JUNCTION_LABELS = {
    0: "Jalan lurus (bukan persimpangan)",
    13: "Simpang tiga (T / Staggered)",
    16: "Perempatan (Crossroads)",
    17: "Lebih dari 4 jalur",
    18: "Akses jalan pribadi",
    19: "Persimpangan lainnya",
    99: "Tidak diketahui",
}
CROSSING_LABELS = {
    0: "Tidak ada penyeberangan",
    12: "Zebra cross (non-lampu)",
    13: "Pelican / Puffin (berlampu)",
    14: "Fase pejalan kaki (lampu lalu lintas)",
    15: "Central refuge / lainnya",
    16: "Jembatan / terowongan",
    17: "Lainnya",
}
WEATHER_LABELS = {
    1: "Cerah (tanpa angin kencang)",
    2: "Hujan (tanpa angin kencang)",
    3: "Salju (tanpa angin kencang)",
    4: "Cerah + angin kencang",
    5: "Hujan + angin kencang",
    6: "Salju + angin kencang",
    7: "Kabut",
    8: "Lainnya",
    9: "Tidak diketahui",
}
SURFACE_LABELS = {
    1: "Kering",
    2: "Basah / lembap",
    3: "Salju",
    4: "Beku / es",
    5: "Genangan / banjir",
    9: "Tidak diketahui",
}
LIGHT_LABELS = {
    1: "Siang hari",
    4: "Malam — lampu jalan menyala",
    5: "Malam — lampu jalan mati",
    6: "Malam — tanpa lampu jalan",
    7: "Gelap — tidak diketahui",
}
URBAN_LABELS = {1: "Perkotaan (Urban)", 2: "Pedesaan (Rural)"}
VEHICLE_OPTIONS = ["Mobil / Taksi", "Sepeda Motor", "Truk / Bus", "Sepeda", "Van", "E-Scooter"]
DEFAULT_CC_MAP = {
    "Mobil / Taksi": 1500,
    "Sepeda Motor": 250,
    "Truk / Bus": 4500,
    "Sepeda": 0,
    "Van": 2000,
    "E-Scooter": 0,
}
CLASS_LABELS_ID = {
    "Fatal": "Fatal (meninggal)",
    "Serious": "Serius (luka berat)",
    "Slight": "Ringan (Slight)",
}

PRESET_LOCATIONS = {
    "London — Trafalgar Square": (51.5074, -0.1278),
    "Manchester — Pusat Kota": (53.4808, -2.2426),
    "Birmingham — Pusat Kota": (52.4862, -1.8904),
    "Edinburgh — Skotlandia": (55.9533, -3.1883),
    "Bristol — Barat Daya": (51.4545, -2.5879),
    "Peak District — Rural 60 mph": (53.3480, -1.8050),
    "M25 London Orbital — Jalan Tol": (51.6820, -0.2200),
}

CACHED_ROUTES = {
    "London -> Brighton": {
        "coords": [[51.507478, -0.127965], [51.484528, -0.109789], [51.426776, -0.131159], [51.393819, -0.114261], [51.384938, -0.121215], [51.344225, -0.11418], [51.287471, -0.155404], [51.273986, -0.151001], [51.265585, -0.128538], [51.228529, -0.115565], [51.203497, -0.128069], [51.110341, -0.138509], [51.093611, -0.160738], [51.085714, -0.198089], [51.068004, -0.204781], [50.911105, -0.192103], [50.89439, -0.162756], [50.878031, -0.164368], [50.864244, -0.152013], [50.840884, -0.15063], [50.83267, -0.134159], [50.822494, -0.136514]],
        "distance_km": 85.8,
        "duration_min": 99.0,
    },
    "Manchester -> Leeds": {
        "coords": [[53.480795, -2.242556], [53.486339, -2.236003], [53.489734, -2.241712], [53.503928, -2.235648], [53.51575, -2.24938], [53.523487, -2.249167], [53.539533, -2.238436], [53.549927, -2.262008], [53.565958, -2.235761], [53.582477, -2.193171], [53.586435, -2.159857], [53.594596, -2.128757], [53.608626, -2.094726], [53.624306, -2.075039], [53.631022, -2.008759], [53.647322, -1.934937], [53.644766, -1.895792], [53.672045, -1.832449], [53.686105, -1.764834], [53.700799, -1.744494], [53.718312, -1.744749], [53.743589, -1.718215], [53.745885, -1.706424], [53.741164, -1.683637], [53.748625, -1.639692], [53.746835, -1.623875], [53.771964, -1.588204], [53.780806, -1.568795], [53.79427, -1.568752], [53.8008, -1.549102]],
        "distance_km": 70.1,
        "duration_min": 59.0,
    },
    "Birmingham -> Bristol": {
        "coords": [[52.48628, -1.890226], [52.480901, -1.90572], [52.486418, -1.940133], [52.467121, -1.97746], [52.461327, -2.008175], [52.413004, -2.02632], [52.397562, -2.053284], [52.377643, -2.046985], [52.366253, -2.066593], [52.327755, -2.086068], [52.293802, -2.120182], [52.27399, -2.122096], [52.262742, -2.137074], [52.23743, -2.136117], [52.156884, -2.189814], [52.130031, -2.200718], [52.113218, -2.195864], [52.055049, -2.139948], [52.018904, -2.120247], [51.94421, -2.125954], [51.915187, -2.149926], [51.874549, -2.153014], [51.826625, -2.21235], [51.796178, -2.291383], [51.726373, -2.350572], [51.703805, -2.38805], [51.668646, -2.409234], [51.634222, -2.454968], [51.60902, -2.467588], [51.550749, -2.549132], [51.51257, -2.51678], [51.453819, -2.58709]],
        "distance_km": 141.8,
        "duration_min": 107.0,
    },
    "London -> Oxford": {
        "coords": [[51.507478, -0.127965], [51.510272, -0.138184], [51.523444, -0.147866], [51.519913, -0.170301], [51.521586, -0.201005], [51.515774, -0.217163], [51.513967, -0.25227], [51.526107, -0.274032], [51.534895, -0.340785], [51.547809, -0.39413], [51.549477, -0.433971], [51.559443, -0.475362], [51.563216, -0.550836], [51.572109, -0.57579], [51.582184, -0.587163], [51.597298, -0.63923], [51.597588, -0.673443], [51.610097, -0.714171], [51.614466, -0.749264], [51.610512, -0.790989], [51.624761, -0.826673], [51.630239, -0.872115], [51.656863, -0.901319], [51.662065, -0.918887], [51.661871, -0.940452], [51.665781, -0.953847], [51.697575, -0.988469], [51.715912, -1.024051], [51.736808, -1.099103], [51.762102, -1.164052], [51.762727, -1.196208], [51.741287, -1.19611], [51.727885, -1.203931], [51.721937, -1.234084], [51.727873, -1.24837], [51.748059, -1.260033], [51.75198, -1.257621]],
        "distance_km": 96.2,
        "duration_min": 91.0,
    },
    "Edinburgh -> Glasgow": {
        "coords": [[55.953377, -3.188535], [55.948672, -3.187317], [55.919034, -3.304307], [55.923113, -3.312711], [55.91937, -3.336134], [55.928764, -3.353796], [55.930446, -3.370138], [55.926102, -3.393665], [55.926931, -3.442873], [55.920549, -3.477139], [55.916926, -3.544636], [55.898069, -3.590868], [55.879808, -3.624034], [55.871198, -3.661929], [55.868227, -3.733817], [55.856939, -3.78877], [55.855066, -3.82496], [55.847846, -3.850678], [55.843466, -3.896787], [55.832716, -3.941891], [55.839746, -4.038306], [55.847691, -4.077761], [55.860483, -4.103401], [55.869358, -4.139988], [55.867735, -4.171265], [55.873956, -4.186653], [55.866015, -4.222853], [55.86968, -4.248568], [55.864823, -4.251607]],
        "distance_km": 74.1,
        "duration_min": 64.0,
    },
}

GOOGLE_MAPS_CSS = """
<style>
  .block-container {
    max-width: 1440px;
    padding-top: 1.5rem;
    padding-bottom: 2.5rem;
  }
  [data-testid="stSidebar"] {
    border-right: 1px solid #DADCE0;
  }
  .rg-brand {
    font-size: 1.25rem;
    font-weight: 700;
    color: #202124;
    letter-spacing: -0.02em;
    margin-bottom: 0.1rem;
  }
  .rg-brand-sub {
    font-size: 0.78rem;
    color: #5F6368;
    margin-bottom: 0.8rem;
  }
  .rg-page-title {
    font-size: 1.45rem;
    font-weight: 600;
    color: #202124;
    margin: 0 0 0.25rem 0;
    letter-spacing: -0.015em;
  }
  .rg-strip {
    display: flex;
    flex-wrap: wrap;
    gap: 1.2rem;
    align-items: center;
    background: #F8F9FA;
    border: 1px solid #DADCE0;
    border-radius: 10px;
    padding: 0.65rem 1rem;
    margin-bottom: 1rem;
    font-size: 0.84rem;
    color: #3C4043;
  }
  .rg-strip b {
    color: #202124;
  }
  .rg-strip-sep {
    color: #DADCE0;
  }
  .rg-card {
    background: #FFFFFF;
    border: 1px solid #DADCE0;
    border-radius: 12px;
    padding: 1.35rem 1.4rem;
    box-shadow: 0 1px 3px rgba(60, 64, 67, 0.08);
  }
  .rg-pill {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    padding: 0.28rem 0.65rem;
    border-radius: 999px;
    margin-bottom: 0.7rem;
  }
  .rg-score {
    font-size: 2.85rem;
    font-weight: 700;
    line-height: 1.05;
    color: #202124;
    margin: 0;
    letter-spacing: -0.03em;
  }
  .rg-score-sub {
    font-size: 0.88rem;
    color: #5F6368;
    margin: 0.35rem 0 1rem 0;
  }
  .rg-divider {
    height: 1px;
    background: #E8EAED;
    margin: 0.85rem 0;
  }
  .rg-row {
    display: flex;
    justify-content: space-between;
    font-size: 0.86rem;
    padding: 0.28rem 0;
    color: #3C4043;
  }
  .rg-row span:last-child {
    font-weight: 600;
    color: #202124;
  }
  .rg-bar-label {
    font-size: 0.78rem;
    font-weight: 600;
    color: #5F6368;
    margin-bottom: 0.45rem;
  }
  .rg-bar-track {
    display: flex;
    width: 100%;
    height: 10px;
    border-radius: 999px;
    overflow: hidden;
    background: #E8EAED;
    margin-bottom: 0.55rem;
  }
  .rg-legend {
    display: flex;
    justify-content: space-between;
    font-size: 0.78rem;
    color: #3C4043;
  }
  .rg-dot {
    display: inline-block;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    margin-right: 4px;
  }
  .rg-footnote {
    font-size: 0.75rem;
    color: #5F6368;
    margin-top: 0.9rem;
    line-height: 1.4;
  }
  .rg-cmp-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1rem;
    margin-top: 0.75rem;
  }
  .rg-cmp-label {
    font-size: 0.76rem;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: #5F6368;
    margin-bottom: 0.35rem;
    font-weight: 600;
  }
  .rg-cmp-val {
    font-size: 2rem;
    font-weight: 700;
    color: #202124;
    line-height: 1.1;
  }
  .rg-cmp-meta {
    font-size: 0.82rem;
    color: #5F6368;
    margin-top: 0.3rem;
  }
  [data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #DADCE0;
    border-radius: 10px;
    padding: 0.75rem 0.95rem;
  }
  [data-testid="stMetricLabel"] {
    color: #5F6368;
    font-size: 0.8rem;
  }
</style>
"""

RISK_STYLE_MAP = {
    "RENDAH": ("#137333", "#E6F4EA", "#1E8E3E"),
    "SEDANG": ("#B06000", "#FEF7E0", "#F9AB00"),
    "TINGGI": ("#C2410C", "#FFEDD5", "#EA580C"),
    "SANGAT TINGGI": ("#A50E0E", "#FCE8E6", "#D93025"),
}


# ==============================================================================
# HELPER FUNCTIONS (PORTABEL & DAPAT DI-IMPORT UNTUK SMOKE TEST)
# ==============================================================================
@st.cache_resource(show_spinner="Memuat model dan indeks spasial UK 2025...")
def load_artifacts():
    model_bundle = joblib.load(MODEL_PATH)
    spatial_bundle = joblib.load(SPATIAL_PATH)
    return model_bundle, spatial_bundle


@st.cache_data
def load_test_sample():
    if TEST_SAMPLE_PATH.exists():
        return pd.read_csv(TEST_SAMPLE_PATH)
    return None


def calibrate_proba_matrix(raw_proba: np.ndarray, model_bundle: dict) -> np.ndarray:
    """Kalibrasi probabilitas mentah ke skala peluang asli UK 2025 (jika calibrator tersedia)."""
    cal = model_bundle.get("calibrator")
    if cal is None:
        return raw_proba
    return cal.predict_proba(np.log(np.clip(raw_proba, 1e-6, 1.0)))


def get_uk_percentile(ksi_pct: float, model_bundle: dict) -> int:
    pcts = model_bundle.get("ksi_percentiles")
    if not pcts:
        return 50
    return int(np.clip(np.searchsorted(pcts, ksi_pct), 1, 99))


GB_MAP_BOUNDS = {"min_lat": 49.5, "max_lat": 61.0, "min_lon": -8.5, "max_lon": 2.2}


def make_gb_map(center, zoom: int = 11, min_zoom: int = 6):
    return folium.Map(
        location=center,
        zoom_start=zoom,
        min_zoom=min_zoom,
        max_bounds=True,
        tiles="OpenStreetMap",
        **GB_MAP_BOUNDS,
    )


def haversine_km(p1, p2) -> float:
    lat1, lon1, lat2, lon2 = map(np.radians, [p1[0], p1[1], p2[0], p2[1]])
    dlat, dlon = lat2 - lat1, lon2 - lon1
    a = np.sin(dlat / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2) ** 2
    return float(2 * EARTH_RADIUS_KM * np.arcsin(np.sqrt(a)))


def is_in_gb_coverage(lat: float, lon: float, sp_ctx: dict) -> bool:
    return (49.8 <= lat <= 60.9) and (-7.8 <= lon <= 2.0) and (sp_ctx["nearest_dist_km"] <= 10.0)


def lookup_spatial_context(lat: float, lon: float, spatial_bundle: dict) -> dict:
    """Cari profil jalan terdekat, kepadatan insiden 1 km, dan status hotspot DBSCAN."""
    pt_rad = np.radians([[lat, lon]])
    tree_all = spatial_bundle["balltree_all"]
    dist_rad, idx = tree_all.query(pt_rad, k=1)
    nearest_idx = int(idx[0, 0])
    nearest_dist_km = float(dist_rad[0, 0] * EARTH_RADIUS_KM)
    nearest_lat, nearest_lon = np.degrees(tree_all.data[nearest_idx])
    cnt_1km = int(tree_all.query_radius(pt_rad, r=1.0 / EARTH_RADIUS_KM, count_only=True)[0])

    cols = spatial_bundle["road_profile_cols"]
    vals = spatial_bundle["road_profiles"][nearest_idx]
    profile = {c: int(v) for c, v in zip(cols, vals)}

    core_tree = spatial_bundle["core_tree"]
    d_core, _ = core_tree.query(pt_rad, k=1)
    dist_core_km = float(d_core[0, 0] * EARTH_RADIUS_KM)
    is_hotspot = int(d_core[0, 0] <= spatial_bundle["dbscan_eps_rad"])

    return {
        "nearest_dist_km": nearest_dist_km,
        "nearest_lat": float(nearest_lat),
        "nearest_lon": float(nearest_lon),
        "crash_count_1km": cnt_1km,
        "local_crash_density_1km": float(np.log1p(cnt_1km)),
        "is_hotspot_dbscan": is_hotspot,
        "dist_to_hotspot_km": dist_core_km,
        "road_profile": profile,
    }


def _wmo_to_stats19(wmo_code: int, wind_kmh: float, precip_mm: float, is_day: int, urban_code: int):
    high_wind = wind_kmh >= 35.0
    if wmo_code in (45, 48):
        wx, surf = 7, 2
    elif wmo_code in (71, 73, 75, 77, 85, 86):
        wx, surf = (6 if high_wind else 3), 3
    elif wmo_code in (51, 53, 55, 56, 57, 61, 63, 65, 66, 67, 80, 81, 82, 95, 96, 99) or precip_mm > 0.2:
        wx, surf = (5 if high_wind else 2), 2
    else:
        wx, surf = (4 if high_wind else 1), 1

    if is_day == 1:
        light = 1
    else:
        light = 4 if urban_code == 1 else 6
    return wx, surf, light


@st.cache_data(ttl=600, show_spinner=False)
def fetch_live_weather(lat: float, lon: float, urban_code: int, live_mode: bool = True) -> dict:
    now_uk = datetime.now(ZoneInfo("Europe/London"))
    stats19_dow = ((now_uk.weekday() + 1) % 7) + 1
    fallback = {
        "source": "Offline fallback",
        "temp_c": 11.5,
        "wind_kmh": 14.0,
        "precip_mm": 0.0,
        "is_day": 1 if 7 <= now_uk.hour <= 18 else 0,
        "weather_conditions": 1,
        "road_surface_conditions": 1,
        "light_conditions": 1 if 7 <= now_uk.hour <= 18 else (4 if urban_code == 1 else 6),
        "hour": now_uk.hour,
        "day_of_week": stats19_dow,
        "month": now_uk.month,
        "uk_time_str": now_uk.strftime("%d %b %Y, %H:%M %Z"),
    }
    if not live_mode:
        return fallback
    try:
        url = (
            f"https://api.open-meteo.com/v1/forecast?latitude={lat:.4f}&longitude={lon:.4f}"
            "&current=temperature_2m,precipitation,weather_code,wind_speed_10m,is_day"
            "&timezone=Europe/London"
        )
        r = requests.get(url, timeout=4)
        r.raise_for_status()
        cur = r.json().get("current", {})
        wmo = int(cur.get("weather_code", 0))
        wind = float(cur.get("wind_speed_10m", 10.0))
        precip = float(cur.get("precipitation", 0.0))
        is_day = int(cur.get("is_day", 1))
        wx, surf, light = _wmo_to_stats19(wmo, wind, precip, is_day, urban_code)
        return {
            "source": "Open-Meteo live",
            "temp_c": float(cur.get("temperature_2m", 11.0)),
            "wind_kmh": wind,
            "precip_mm": precip,
            "is_day": is_day,
            "weather_conditions": wx,
            "road_surface_conditions": surf,
            "light_conditions": light,
            "hour": now_uk.hour,
            "day_of_week": stats19_dow,
            "month": now_uk.month,
            "uk_time_str": now_uk.strftime("%d %b %Y, %H:%M %Z"),
        }
    except Exception:
        fallback["source"] = "Offline fallback (API timeout)"
        return fallback


@st.cache_data(ttl=1800, show_spinner=False)
def snap_to_road(lat: float, lon: float, live_mode: bool = True) -> dict:
    """Tempelkan koordinat ke jalan terdekat dan ambil nama jalan via OSRM nearest (1 call cepat)."""
    fallback = {
        "snapped_lat": float(lat),
        "snapped_lon": float(lon),
        "road_name": "",
        "snap_dist_m": 0.0,
        "source": "Koordinat langsung (offline)",
    }
    if not live_mode:
        return fallback
    try:
        url = f"https://router.project-osrm.org/nearest/v1/driving/{lon:.5f},{lat:.5f}?number=1"
        r = requests.get(url, timeout=3)
        r.raise_for_status()
        wps = r.json().get("waypoints", [])
        if not wps:
            return fallback
        wp = wps[0]
        slon, slat = wp["location"]
        return {
            "snapped_lat": float(slat),
            "snapped_lon": float(slon),
            "road_name": str(wp.get("name") or "").strip(),
            "snap_dist_m": float(wp.get("distance", 0.0)),
            "source": "OSRM nearest",
        }
    except Exception:
        fallback["source"] = "Koordinat langsung (API timeout)"
        return fallback


@st.cache_data(ttl=1800, show_spinner=False)
def get_custom_route(p_start: tuple, p_end: tuple, live_mode: bool = True) -> dict:
    """Ambil jalur aspal asli antara 2 titik bebas di UK via OSRM (dengan fallback garis lurus)."""
    if live_mode:
        try:
            url = (
                f"https://router.project-osrm.org/route/v1/driving/"
                f"{p_start[1]:.5f},{p_start[0]:.5f};{p_end[1]:.5f},{p_end[0]:.5f}"
                "?overview=simplified&geometries=geojson"
            )
            r = requests.get(url, timeout=4)
            r.raise_for_status()
            rt = r.json()["routes"][0]
            coords = [[c[1], c[0]] for c in rt["geometry"]["coordinates"]]
            return {
                "coords": coords,
                "distance_km": round(rt["distance"] / 1000.0, 2),
                "duration_min": max(1.0, round(rt["duration"] / 60.0, 0)),
                "source": "OSRM live",
            }
        except Exception:
            pass
    # Fallback offline: interpolasi 10 titik lurus
    lats = np.linspace(p_start[0], p_end[0], 10)
    lons = np.linspace(p_start[1], p_end[1], 10)
    dist_km = haversine_km(p_start, p_end)
    return {
        "coords": [[float(a), float(b)] for a, b in zip(lats, lons)],
        "distance_km": round(dist_km, 2),
        "duration_min": max(1.0, round(dist_km / 0.8, 0)),
        "source": "Estimasi garis lurus (offline)",
    }


@st.cache_data(ttl=1800, show_spinner=False)
def get_route_data(route_name: str, live_mode: bool = True) -> dict:
    cached = CACHED_ROUTES[route_name]
    if not live_mode:
        return {**cached, "source": "Cache offline UK"}
    try:
        p0, p1 = cached["coords"][0], cached["coords"][-1]
        url = (
            f"https://router.project-osrm.org/route/v1/driving/"
            f"{p0[1]},{p0[0]};{p1[1]},{p1[0]}?overview=simplified&geometries=geojson"
        )
        r = requests.get(url, timeout=4)
        r.raise_for_status()
        rt = r.json()["routes"][0]
        coords = [[c[1], c[0]] for c in rt["geometry"]["coordinates"]]
        return {
            "coords": coords,
            "distance_km": round(rt["distance"] / 1000.0, 1),
            "duration_min": round(rt["duration"] / 60.0, 0),
            "source": "OSRM live",
        }
    except Exception:
        return {**cached, "source": "Cache offline (API timeout)"}


def predict_row(row: dict, model_bundle: dict) -> dict:
    pipe = model_bundle["pipeline"]
    cols = model_bundle["feature_cols"]
    mult = np.array(model_bundle.get("class_multipliers", [1.0, 1.0, 1.0]))
    names = model_bundle["class_names"]
    df_one = pd.DataFrame([{c: row[c] for c in cols}])
    raw = pipe.predict_proba(df_one)
    proba = calibrate_proba_matrix(raw, model_bundle)[0]
    pred_idx = int(np.argmax(proba * mult))
    p_ksi = float(proba[0] + proba[1])
    return {
        "pred_class": names[pred_idx],
        "p_fatal": float(proba[0]),
        "p_serious": float(proba[1]),
        "p_slight": float(proba[2]),
        "p_ksi": p_ksi,
        "uk_percentile": get_uk_percentile(p_ksi * 100.0, model_bundle),
    }


def explain_local_ksi(row: dict, model_bundle: dict) -> pd.DataFrame:
    """Kontribusi lokal berbasis perturbation pada probabilitas KSI terkalibrasi vs baseline UK."""
    base = model_bundle["baseline_row"]
    cols = model_bundle["feature_cols"]
    pipe = model_bundle["pipeline"]

    cur_raw = pipe.predict_proba(pd.DataFrame([{c: row[c] for c in cols}]))
    cur_ksi = float(calibrate_proba_matrix(cur_raw, model_bundle)[0][:2].sum())

    groups = {
        "Batas kecepatan": ["speed_limit"],
        "Pencahayaan": ["light_conditions"],
        "Cuaca & permukaan": ["weather_conditions", "road_surface_conditions"],
        "Area (kota / desa)": ["urban_or_rural_area"],
        "Tipe & kelas jalan": ["road_type", "first_road_class"],
        "Simpang & penyeberangan": ["junction_detail", "pedestrian_crossing"],
        "Jenis kendaraan": ["ada_mobil", "ada_motor", "ada_truk_bus", "ada_sepeda", "ada_van", "ada_escooter"],
        "Profil pengemudi": ["avg_driver_age", "avg_engine_cc", "ada_supir_pria", "ada_supir_wanita", "ada_supir_tidak_diketahui"],
        "Lokasi & kepadatan": ["latitude", "longitude", "local_crash_density_1km", "is_hotspot_dbscan"],
        "Waktu (jam / hari)": ["hour", "day_of_week", "month"],
    }
    gnames = list(groups.keys())
    perturbed_rows = []
    for gname in gnames:
        r_mod = {c: row[c] for c in cols}
        for fc in groups[gname]:
            r_mod[fc] = base[fc]
        perturbed_rows.append(r_mod)

    probs_raw = pipe.predict_proba(pd.DataFrame(perturbed_rows))
    probs_cal = calibrate_proba_matrix(probs_raw, model_bundle)
    deltas = (cur_ksi - probs_cal[:, :2].sum(axis=1)) * 100.0
    out = pd.DataFrame({"Faktor": gnames, "Dampak_KSI_pct": deltas})
    return out.reindex(out["Dampak_KSI_pct"].abs().sort_values(ascending=True).index).reset_index(drop=True)


def risk_level_info(ksi_pct: float, pred_class: str | None = None):
    """Pemetaan level risiko konsisten antara skor KSI terkalibrasi dan prediksi kelas."""
    if pred_class == "Fatal" or ksi_pct >= 45.0:
        return "SANGAT TINGGI", "#D93025"
    elif pred_class == "Serious" or ksi_pct >= 32.0:
        return "TINGGI", "#EA580C"
    elif ksi_pct >= 22.0:
        return "SEDANG", "#F9AB00"
    else:
        return "RENDAH", "#1E8E3E"


def make_vehicle_flags(choice: str) -> dict:
    return {
        "ada_mobil": int(choice == "Mobil / Taksi"),
        "ada_motor": int(choice == "Sepeda Motor"),
        "ada_truk_bus": int(choice == "Truk / Bus"),
        "ada_sepeda": int(choice == "Sepeda"),
        "ada_van": int(choice == "Van"),
        "ada_escooter": int(choice == "E-Scooter"),
    }


def build_feature_row(lat, lon, sp_ctx, speed_limit, wx, surf, light, hour, dow, month,
                      vehicle_choice, driver_age, engine_cc, gender_choice, road_override=None):
    rp = sp_ctx["road_profile"]
    vf = make_vehicle_flags(vehicle_choice)
    return {
        "day_of_week": int(dow),
        "hour": int(hour),
        "month": int(month),
        "speed_limit": int(speed_limit),
        "avg_driver_age": float(driver_age),
        "avg_engine_cc": float(engine_cc),
        "road_type": int(road_override.get("road_type", rp["road_type"])) if road_override else int(rp["road_type"]),
        "first_road_class": int(road_override.get("first_road_class", rp["first_road_class"])) if road_override else int(rp["first_road_class"]),
        "urban_or_rural_area": int(road_override.get("urban_or_rural_area", rp["urban_or_rural_area"])) if road_override else int(rp["urban_or_rural_area"]),
        "junction_detail": int(road_override.get("junction_detail", rp["junction_detail"])) if road_override else int(rp["junction_detail"]),
        "pedestrian_crossing": int(road_override.get("pedestrian_crossing", rp["pedestrian_crossing"])) if road_override else int(rp["pedestrian_crossing"]),
        "weather_conditions": int(wx),
        "road_surface_conditions": int(surf),
        "light_conditions": int(light),
        "ada_supir_pria": int(gender_choice == "Pria"),
        "ada_supir_wanita": int(gender_choice == "Wanita"),
        "ada_supir_tidak_diketahui": int(gender_choice == "Tidak Diketahui"),
        "latitude": float(lat),
        "longitude": float(lon),
        "local_crash_density_1km": float(sp_ctx["local_crash_density_1km"]),
        "is_hotspot_dbscan": int(sp_ctx["is_hotspot_dbscan"]),
        **vf,
    }


def render_risk_card(pred: dict, uk_avg_ksi: float):
    ksi_pct = pred["p_ksi"] * 100.0
    p_fat = pred["p_fatal"] * 100.0
    p_ser = pred["p_serious"] * 100.0
    p_sli = pred["p_slight"] * 100.0
    lbl, _ = risk_level_info(ksi_pct, pred["pred_class"])
    fg, bg, _ = RISK_STYLE_MAP[lbl]
    uk_pct = pred["uk_percentile"]
    rank_text = (
        f"Lebih aman dari {100 - uk_pct}% lokasi UK"
        if ksi_pct < uk_avg_ksi
        else f"Lebih berisiko dari {uk_pct}% lokasi UK"
    )
    kelas_id = CLASS_LABELS_ID.get(pred["pred_class"], pred["pred_class"])

    threshold_note = ""
    if pred["pred_class"] in ("Fatal", "Serious") and p_sli > max(p_ser, p_fat):
        threshold_note = (
            '  <div class="rg-footnote" style="margin-top:0.55rem;color:#3C4043;">'
            '    Ambang peringatan peka keselamatan (Macro F2) aktif: kelas Fatal/Serius dipicu lebih awal '
            '    karena prevalensi Fatal asli UK hanya 1,4%.'
            '  </div>'
        )
    html = (
        f'<div class="rg-card">'
        f'  <span class="rg-pill" style="color:{fg};background:{bg};">RISIKO {lbl}</span>'
        f'  <div class="rg-score">{ksi_pct:.1f}%</div>'
        f'  <div class="rg-score-sub">Peluang luka serius atau fatal (KSI) jika terjadi kecelakaan</div>'
        f'  <div class="rg-divider"></div>'
        f'  <div class="rg-row"><span>Rata-rata UK 2025</span><span>{uk_avg_ksi:.1f}%</span></div>'
        f'  <div class="rg-row"><span>Posisi risiko</span><span>{rank_text}</span></div>'
        f'  <div class="rg-row"><span>Prediksi kelas</span><span>{kelas_id}</span></div>'
        f'  <div class="rg-divider"></div>'
        f'  <div class="rg-bar-label">Proporsi prediksi tingkat keparahan</div>'
        f'  <div class="rg-bar-track">'
        f'    <div style="width:{p_sli:.1f}%;background:#1E8E3E;"></div>'
        f'    <div style="width:{p_ser:.1f}%;background:#F9AB00;"></div>'
        f'    <div style="width:{p_fat:.1f}%;background:#D93025;"></div>'
        f'  </div>'
        f'  <div class="rg-legend">'
        f'    <span><span class="rg-dot" style="background:#1E8E3E;"></span>Ringan <b>{p_sli:.1f}%</b></span>'
        f'    <span><span class="rg-dot" style="background:#F9AB00;"></span>Serius <b>{p_ser:.1f}%</b></span>'
        f'    <span><span class="rg-dot" style="background:#D93025;"></span>Fatal <b>{p_fat:.1f}%</b></span>'
        f'  </div>'
        f'{threshold_note}'
        f'  <div class="rg-footnote">'
        f'    Catatan: STATS19 hanya merekam kecelakaan berujung luka. '
        f'    Skor sudah dikalibrasi ke prevalensi asli UK 2025 (conditional severity).'
        f'  </div>'
        f'</div>'
    )
    st.markdown(html, unsafe_allow_html=True)


def render_xai_chart(row: dict, model_bundle: dict, height: int = 290):
    xai_all = explain_local_ksi(row, model_bundle)
    xai_sig = xai_all[xai_all["Dampak_KSI_pct"].abs() >= 0.3].tail(6)
    if xai_sig.empty:
        st.info("Semua faktor pada kondisi ini berada dekat rata-rata UK (selisih masing-masing kurang dari 0,3% poin).")
        return
    up_rows = xai_sig[xai_sig["Dampak_KSI_pct"] > 0].sort_values("Dampak_KSI_pct", ascending=False)
    dn_rows = xai_sig[xai_sig["Dampak_KSI_pct"] < 0].sort_values("Dampak_KSI_pct", ascending=True)
    notes = []
    if not up_rows.empty:
        notes.append(f"Paling menaikkan risiko: **{up_rows.iloc[0]['Faktor']}** ({up_rows.iloc[0]['Dampak_KSI_pct']:+.1f}% poin)")
    if not dn_rows.empty:
        notes.append(f"Paling menurunkan risiko: **{dn_rows.iloc[0]['Faktor']}** ({dn_rows.iloc[0]['Dampak_KSI_pct']:+.1f}% poin)")
    if notes:
        st.caption(" | ".join(notes))

    bar_colors = ["#D93025" if v > 0 else "#1E8E3E" for v in xai_sig["Dampak_KSI_pct"]]
    fig_x = go.Figure(go.Bar(
        x=xai_sig["Dampak_KSI_pct"],
        y=xai_sig["Faktor"],
        orientation="h",
        marker_color=bar_colors,
        text=[f"{v:+.1f}%" for v in xai_sig["Dampak_KSI_pct"]],
        textposition="outside",
        textfont=dict(color="#202124", size=12),
    ))
    max_abs = max(2.0, float(xai_sig["Dampak_KSI_pct"].abs().max()) * 1.28)
    fig_x.update_layout(
        height=height,
        margin=dict(l=10, r=40, t=12, b=32),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#202124"),
        xaxis=dict(
            range=[-max_abs, max_abs],
            title="Perubahan skor KSI dibanding rata-rata UK (% poin)",
            gridcolor="#E8EAED",
            zerolinecolor="#9AA0A6",
        ),
        yaxis=dict(gridcolor="#FFFFFF"),
    )
    st.plotly_chart(fig_x, width="stretch")


# ==============================================================================
# MAIN UI
# ==============================================================================
def main():
    st.markdown(GOOGLE_MAPS_CSS, unsafe_allow_html=True)
    model_bundle, spatial_bundle = load_artifacts()
    bp = model_bundle["best_params"]
    uk_avg_ksi = float(model_bundle.get("uk_baseline_ksi_pct", 26.2))
    uk_avg_fatal = float(model_bundle.get("uk_baseline_fatal_pct", 1.4))

    if "sel_lat" not in st.session_state:
        st.session_state.sel_lat = 51.5074
        st.session_state.sel_lon = -0.1278

    # ------------------------------------------------------------------
    # SIDEBAR NAVIGASI & KONTROL (POLA GOOGLE MAPS DRAWER)
    # ------------------------------------------------------------------
    with st.sidebar:
        st.markdown('<div class="rg-brand">RoadGuard UK</div>', unsafe_allow_html=True)
        st.markdown('<div class="rg-brand-sub">Analisis Risiko Jalan Raya Inggris (STATS19 2025)</div>', unsafe_allow_html=True)
        page = st.radio(
            "Menu",
            ["Cek Lokasi", "Cek Rute", "Peta Zona Rawan", "Data & Audit Model"],
            label_visibility="collapsed",
        )
        st.markdown("---")

        # Kontrol kontekstual per halaman
        if page == "Cek Lokasi":
            preset_name = st.selectbox("Lokasi preset UK", list(PRESET_LOCATIONS.keys()), index=0)
            if st.button("Pindahkan peta ke lokasi preset", width="stretch"):
                st.session_state.sel_lat, st.session_state.sel_lon = PRESET_LOCATIONS[preset_name]
            vehicle_choice = st.selectbox("Jenis kendaraan", VEHICLE_OPTIONS, index=0)
            c_s1, c_s2 = st.columns(2)
            driver_age = c_s1.slider("Usia (th)", 16, 85, st.session_state.get("shared_age", 32), key="loc_age")
            gender_choice = c_s2.selectbox(
                "Pengemudi",
                ["Pria", "Wanita", "Tidak Diketahui"],
                index=["Pria", "Wanita", "Tidak Diketahui"].index(st.session_state.get("shared_gender", "Pria")),
                key="loc_gender",
            )
            st.session_state["shared_age"] = int(driver_age)
            st.session_state["shared_gender"] = gender_choice
            sp_ctx = lookup_spatial_context(st.session_state.sel_lat, st.session_state.sel_lon, spatial_bundle)
            in_gb = is_in_gb_coverage(st.session_state.sel_lat, st.session_state.sel_lon, sp_ctx)
            rp = sp_ctx["road_profile"]
            live_mode_val = st.session_state.get("live_mode_toggle", True)
            wx_info = fetch_live_weather(
                st.session_state.sel_lat, st.session_state.sel_lon,
                rp["urban_or_rural_area"], live_mode=(live_mode_val and in_gb),
            )

            with st.expander("Ubah kondisi jalan & cuaca", expanded=False):
                default_speed = int(rp["speed_limit"]) if rp["speed_limit"] in [20, 30, 40, 50, 60, 70] else 30
                speed_limit = st.select_slider("Batas kecepatan (mph)", [20, 30, 40, 50, 60, 70], value=default_speed)
                engine_cc = st.number_input(
                    "Kapasitas mesin (cc)", 0, 12000, DEFAULT_CC_MAP[vehicle_choice],
                    step=50, key=f"cc_{vehicle_choice}",
                )
                wx_code = st.selectbox(
                    "Cuaca", list(WEATHER_LABELS.keys()),
                    format_func=lambda k: WEATHER_LABELS[k],
                    index=list(WEATHER_LABELS.keys()).index(wx_info["weather_conditions"]),
                )
                surf_code = st.selectbox(
                    "Permukaan jalan", list(SURFACE_LABELS.keys()),
                    format_func=lambda k: SURFACE_LABELS[k],
                    index=list(SURFACE_LABELS.keys()).index(wx_info["road_surface_conditions"]),
                )
                light_code = st.selectbox(
                    "Pencahayaan", list(LIGHT_LABELS.keys()),
                    format_func=lambda k: LIGHT_LABELS[k],
                    index=list(LIGHT_LABELS.keys()).index(wx_info["light_conditions"]),
                )
                urban_code = st.selectbox(
                    "Area", list(URBAN_LABELS.keys()),
                    format_func=lambda k: URBAN_LABELS[k],
                    index=0 if rp["urban_or_rural_area"] == 1 else 1,
                )

        elif page == "Cek Rute":
            route_mode = st.radio(
                "Mode rute",
                ["Rute preset populer", "Pilih 2 titik bebas di peta UK"],
            )
            if route_mode == "Rute preset populer":
                route_name = st.selectbox("Pilih rute UK", list(CACHED_ROUTES.keys()), index=0)
            else:
                if "custom_pts" not in st.session_state:
                    st.session_state.custom_pts = []
                if st.button("Reset titik rute", width="stretch"):
                    st.session_state.custom_pts = []
                    st.session_state.pop("custom_route_err", None)
                    st.session_state.pop("last_custom_click", None)
            r_veh = st.selectbox("Jenis kendaraan", ["Mobil / Taksi", "Sepeda Motor", "Truk / Bus", "Sepeda", "Van"])
            c_r1, c_r2 = st.columns(2)
            r_age = c_r1.slider("Usia (th)", 16, 85, st.session_state.get("shared_age", 32), key="route_age")
            r_gender = c_r2.selectbox(
                "Pengemudi",
                ["Pria", "Wanita", "Tidak Diketahui"],
                index=["Pria", "Wanita", "Tidak Diketahui"].index(st.session_state.get("shared_gender", "Pria")),
                key="route_gender",
            )
            st.session_state["shared_age"] = int(r_age)
            st.session_state["shared_gender"] = r_gender
            r_light = st.selectbox(
                "Waktu perjalanan", [1, 4, 6],
                format_func=lambda k: {1: "Siang hari", 4: "Malam berlampu", 6: "Malam tanpa lampu"}[k],
            )
            r_wx = st.selectbox(
                "Kondisi cuaca", [1, 2],
                format_func=lambda k: {1: "Cerah / kering", 2: "Hujan / basah"}[k],
            )
            with st.expander("Kapasitas mesin (cc)", expanded=False):
                r_cc = st.number_input(
                    "Kapasitas mesin (cc)", 0, 12000, DEFAULT_CC_MAP[r_veh],
                    step=50, key=f"route_cc_{r_veh}",
                )

        elif page == "Peta Zona Rawan":
            sev_filter = st.multiselect("Tingkat keparahan", ["Fatal", "Serious"], default=["Fatal", "Serious"])
            veh_filter = st.selectbox(
                "Filter kendaraan",
                ["Semua KSI", "Melibatkan motor", "Melibatkan truk / bus", "Melibatkan sepeda"],
            )
            only_hotspot = st.checkbox("Tampilkan hotspot DBSCAN saja", value=True)

        st.markdown("---")
        live_mode = st.toggle(
            "Gunakan cuaca & rute live",
            value=True,
            key="live_mode_toggle",
            help="Mengambil data real-time dari Open-Meteo dan OSRM. Matikan untuk mode offline.",
        )
        st.caption(f"Patokan UK 2025: KSI {uk_avg_ksi:.1f}% | Fatal {uk_avg_fatal:.1f}%")
        st.caption("Maheswara • Al Qarnie • Daffa — Telkom University")

    # ==================================================================
    # HALAMAN 1: CEK LOKASI (MAP HERO + 1 KARTU HASIL)
    # ==================================================================
    if page == "Cek Lokasi":
        lat, lon = st.session_state.sel_lat, st.session_state.sel_lon
        st.markdown('<h1 class="rg-page-title">Cek Risiko Lokasi</h1>', unsafe_allow_html=True)

        if not in_gb:
            col_map, col_card = st.columns([1.75, 1.0], gap="large")
            with col_map:
                m_out = make_gb_map([53.5, -1.8], zoom=6, min_zoom=6)
                folium.Marker(
                    [lat, lon],
                    popup=f"Di luar jangkauan ({lat:.4f}, {lon:.4f})",
                    icon=folium.Icon(color="gray", icon="ban-circle"),
                ).add_to(m_out)
                map_out = st_folium(
                    m_out, height=480, use_container_width=True,
                    returned_objects=["last_clicked"], key="risk_point_map",
                )
                if map_out and map_out.get("last_clicked"):
                    clat = map_out["last_clicked"]["lat"]
                    clon = map_out["last_clicked"]["lng"]
                    if abs(clat - lat) > 1e-4 or abs(clon - lon) > 1e-4:
                        st.session_state.sel_lat = clat
                        st.session_state.sel_lon = clon
                        st.rerun()
                st.caption("Peta dikunci pada wilayah Inggris Raya (Great Britain). Klik daratan UK untuk melihat prediksi.")

            with col_card:
                out_html = (
                    '<div class="rg-card">'
                    '  <span class="rg-pill" style="color:#3C4043;background:#F1F3F4;">DI LUAR JANGKAUAN DATA UK</span>'
                    '  <div class="rg-score" style="font-size:1.75rem;margin-top:0.2rem;">Prediksi dinonaktifkan</div>'
                    f'  <div class="rg-score-sub">Koordinat ({lat:.4f}, {lon:.4f}) berada <b>{sp_ctx["nearest_dist_km"]:.1f} km</b> '
                    '  dari titik jalan terdekat pada dataset STATS19 Great Britain (Inggris, Skotlandia, dan Wales).</div>'
                    '  <div class="rg-divider"></div>'
                    '  <div class="rg-footnote" style="margin-top:0;">'
                    '    Untuk menjaga akurasi ilmiah, model tidak menampilkan skor risiko di area laut, Irlandia Utara, atau negara lain.'
                    '  </div>'
                    '</div>'
                )
                st.markdown(out_html, unsafe_allow_html=True)
                st.markdown("<div style='height:0.65rem'></div>", unsafe_allow_html=True)
                if st.button("Pindahkan ke jalan UK terdekat", type="primary", width="stretch"):
                    st.session_state.sel_lat = sp_ctx["nearest_lat"]
                    st.session_state.sel_lon = sp_ctx["nearest_lon"]
                    st.rerun()
                if st.button("Kembali ke London", width="stretch"):
                    st.session_state.sel_lat, st.session_state.sel_lon = 51.5074, -0.1278
                    st.rerun()
            return

        snap = snap_to_road(lat, lon, live_mode=live_mode)
        pin_lat = snap["snapped_lat"] if snap["snap_dist_m"] <= 500 else lat
        pin_lon = snap["snapped_lon"] if snap["snap_dist_m"] <= 500 else lon
        road_name_txt = f"{snap['road_name']} • " if snap["road_name"] and snap["snap_dist_m"] <= 500 else ""

        hotspot_label = (
            f"Hotspot DBSCAN ({sp_ctx['crash_count_1km']} insiden / 1 km)"
            if sp_ctx["is_hotspot_dbscan"]
            else f"Di luar hotspot ({sp_ctx['crash_count_1km']} insiden / 1 km)"
        )
        area_label = "Urban" if urban_code == 1 else "Rural"
        strip_html = (
            f'<div class="rg-strip">'
            f'  <span>Lokasi: <b>{road_name_txt}{pin_lat:.4f}, {pin_lon:.4f}</b></span>'
            f'  <span class="rg-strip-sep">|</span>'
            f'  <span>Cuaca ({wx_info["source"]}): <b>{wx_info["temp_c"]:.1f} C, angin {wx_info["wind_kmh"]:.0f} km/j</b></span>'
            f'  <span class="rg-strip-sep">|</span>'
            f'  <span>Jalan: <b>{speed_limit} mph, {area_label}</b></span>'
            f'  <span class="rg-strip-sep">|</span>'
            f'  <span>Zona: <b>{hotspot_label}</b></span>'
            f'</div>'
        )
        st.markdown(strip_html, unsafe_allow_html=True)

        row_cur = build_feature_row(
            pin_lat, pin_lon, sp_ctx, speed_limit, wx_code, surf_code, light_code,
            wx_info["hour"], wx_info["day_of_week"], wx_info["month"],
            vehicle_choice, driver_age, engine_cc, gender_choice,
            road_override={"urban_or_rural_area": urban_code},
        )
        pred = predict_row(row_cur, model_bundle)
        ksi_pct = pred["p_ksi"] * 100.0
        lbl_risk, _ = risk_level_info(ksi_pct, pred["pred_class"])

        col_map, col_card = st.columns([1.75, 1.0], gap="large")
        with col_map:
            pin_color = "red" if sp_ctx["is_hotspot_dbscan"] else "blue"
            m = make_gb_map([pin_lat, pin_lon], zoom=12, min_zoom=6)
            popup_txt = snap["road_name"] if snap["road_name"] else f"{pin_lat:.4f}, {pin_lon:.4f}"
            folium.Marker(
                [pin_lat, pin_lon],
                popup=popup_txt,
                tooltip=f"Pin menempel ke jalan: {popup_txt}",
                icon=folium.Icon(color=pin_color, icon="info-sign"),
            ).add_to(m)
            folium.Circle(
                [pin_lat, pin_lon],
                radius=1000,
                color="#D93025" if sp_ctx["is_hotspot_dbscan"] else "#1A73E8",
                fill=True,
                fill_opacity=0.08,
                weight=1.5,
                tooltip="Radius 1 km (area hitung kepadatan insiden historis)",
            ).add_to(m)
            map_out = st_folium(
                m, height=480, use_container_width=True,
                returned_objects=["last_clicked"], key="risk_point_map",
            )
            if map_out and map_out.get("last_clicked"):
                clat = map_out["last_clicked"]["lat"]
                clon = map_out["last_clicked"]["lng"]
                if abs(clat - lat) > 1e-4 or abs(clon - lon) > 1e-4:
                    st.session_state.sel_lat = clat
                    st.session_state.sel_lon = clon
                    st.rerun()
            st.caption("Klik titik di jalan Inggris untuk menempelkan pin otomatis. Untuk memindai sepanjang ruas jalan tertentu, gunakan menu Cek Rute -> Pilih 2 titik bebas.")

        with col_card:
            render_risk_card(pred, uk_avg_ksi)

        st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)
        tab_xai, tab_wi = st.tabs(["Faktor Penyebab", "Simulasi Ubah Kondisi (What-If)"])

        with tab_xai:
            xai_all = explain_local_ksi(row_cur, model_bundle)
            xai_sig = xai_all[xai_all["Dampak_KSI_pct"].abs() >= 0.3].tail(6)
            if xai_sig.empty:
                st.info("Semua faktor pada kondisi ini berada dekat rata-rata UK (selisih masing-masing kurang dari 0,3% poin).")
            else:
                up_rows = xai_sig[xai_sig["Dampak_KSI_pct"] > 0].sort_values("Dampak_KSI_pct", ascending=False)
                dn_rows = xai_sig[xai_sig["Dampak_KSI_pct"] < 0].sort_values("Dampak_KSI_pct", ascending=True)
                notes = []
                if not up_rows.empty:
                    notes.append(f"Paling menaikkan risiko: **{up_rows.iloc[0]['Faktor']}** ({up_rows.iloc[0]['Dampak_KSI_pct']:+.1f}% poin)")
                if not dn_rows.empty:
                    notes.append(f"Paling menurunkan risiko: **{dn_rows.iloc[0]['Faktor']}** ({dn_rows.iloc[0]['Dampak_KSI_pct']:+.1f}% poin)")
                if notes:
                    st.caption(" | ".join(notes))

                bar_colors = ["#D93025" if v > 0 else "#1E8E3E" for v in xai_sig["Dampak_KSI_pct"]]
                fig_x = go.Figure(go.Bar(
                    x=xai_sig["Dampak_KSI_pct"],
                    y=xai_sig["Faktor"],
                    orientation="h",
                    marker_color=bar_colors,
                    text=[f"{v:+.1f}%" for v in xai_sig["Dampak_KSI_pct"]],
                    textposition="outside",
                    textfont=dict(color="#202124", size=12),
                ))
                max_abs = max(2.0, float(xai_sig["Dampak_KSI_pct"].abs().max()) * 1.28)
                fig_x.update_layout(
                    height=290,
                    margin=dict(l=10, r=40, t=12, b=32),
                    paper_bgcolor="#FFFFFF",
                    plot_bgcolor="#FFFFFF",
                    font=dict(color="#202124"),
                    xaxis=dict(
                        range=[-max_abs, max_abs],
                        title="Perubahan skor KSI dibanding rata-rata UK (% poin)",
                        gridcolor="#E8EAED",
                        zerolinecolor="#9AA0A6",
                    ),
                    yaxis=dict(gridcolor="#FFFFFF"),
                )
                st.plotly_chart(fig_x, width="stretch")

        with tab_wi:
            cur_sig = (int(speed_limit), int(light_code), vehicle_choice)
            if st.session_state.get("wi_base_sig") != cur_sig:
                st.session_state.wi_base_sig = cur_sig
                st.session_state.wi_speed = int(speed_limit)
                st.session_state.wi_light = int(light_code)
                st.session_state.wi_veh = vehicle_choice

            b1, b2, b3, b4 = st.columns(4)
            if b1.button("Turunkan -20 mph", width="stretch"):
                st.session_state.wi_speed = max(20, int(speed_limit) - 20)
            if b2.button("Ubah ke Siang Cerah", width="stretch"):
                st.session_state.wi_light = 1
            if b3.button("Simulasi: Motor Malam 60 mph", width="stretch"):
                st.session_state.wi_speed = 60
                st.session_state.wi_light = 6
                st.session_state.wi_veh = "Sepeda Motor"
            if b4.button("Reset ke Kondisi Awal", width="stretch"):
                st.session_state.wi_speed = int(speed_limit)
                st.session_state.wi_light = int(light_code)
                st.session_state.wi_veh = vehicle_choice

            wc1, wc2, wc3 = st.columns(3)
            wi_speed = wc1.select_slider("Batas kecepatan simulasi (mph)", [20, 30, 40, 50, 60, 70], key="wi_speed")
            wi_light = wc2.selectbox(
                "Pencahayaan simulasi", list(LIGHT_LABELS.keys()),
                format_func=lambda k: LIGHT_LABELS[k], key="wi_light",
            )
            wi_veh = wc3.selectbox("Kendaraan simulasi", VEHICLE_OPTIONS, key="wi_veh")

            is_changed = (wi_speed != int(speed_limit)) or (wi_light != int(light_code)) or (wi_veh != vehicle_choice)
            if not is_changed:
                st.info("Pilih salah satu skenario cepat di atas atau ubah nilai simulasi untuk melihat perbandingan risiko.")
            else:
                row_wi = build_feature_row(
                    lat, lon, sp_ctx, wi_speed, wx_code, surf_code, wi_light,
                    wx_info["hour"], wx_info["day_of_week"], wx_info["month"],
                    wi_veh, driver_age, DEFAULT_CC_MAP[wi_veh], gender_choice,
                    road_override={"urban_or_rural_area": urban_code},
                )
                pred_wi = predict_row(row_wi, model_bundle)
                ksi_wi = pred_wi["p_ksi"] * 100.0
                delta_ksi = ksi_wi - ksi_pct
                lbl_wi, _ = risk_level_info(ksi_wi, pred_wi["pred_class"])
                fg_0, bg_0, _ = RISK_STYLE_MAP[lbl_risk]
                fg_1, bg_1, _ = RISK_STYLE_MAP[lbl_wi]
                delta_color = "#D93025" if delta_ksi > 0 else "#137333"
                delta_word = "naik" if delta_ksi > 0 else "turun"
                kelas_wi = CLASS_LABELS_ID.get(pred_wi["pred_class"], pred_wi["pred_class"])
                if lbl_wi != lbl_risk:
                    cmp_note = f"Level risiko {delta_word} dari {lbl_risk} ke {lbl_wi} ({kelas_wi})"
                else:
                    cmp_note = f"Risiko {delta_word} (tetap level {lbl_wi}, {kelas_wi})"

                cmp_html = (
                    f'<div class="rg-cmp-grid">'
                    f'  <div class="rg-card">'
                    f'    <div class="rg-cmp-label">Kondisi Awal</div>'
                    f'    <div class="rg-cmp-val">{ksi_pct:.1f}%</div>'
                    f'    <div class="rg-cmp-meta"><span class="rg-pill" style="color:{fg_0};background:{bg_0};margin:0.35rem 0 0 0;">{lbl_risk}</span> &nbsp; {CLASS_LABELS_ID.get(pred["pred_class"], pred["pred_class"])}</div>'
                    f'  </div>'
                    f'  <div class="rg-card">'
                    f'    <div class="rg-cmp-label">Setelah Diubah</div>'
                    f'    <div class="rg-cmp-val">{ksi_wi:.1f}% <span style="font-size:1rem;color:{delta_color};font-weight:600;">({delta_ksi:+.1f}% poin)</span></div>'
                    f'    <div class="rg-cmp-meta"><span class="rg-pill" style="color:{fg_1};background:{bg_1};margin:0.35rem 0 0 0;">{lbl_wi}</span> &nbsp; {cmp_note}</div>'
                    f'  </div>'
                    f'</div>'
                )
                st.markdown(cmp_html, unsafe_allow_html=True)

    # ==================================================================
    # HALAMAN 2: CEK RUTE (KOTA A -> KOTA B)
    # ==================================================================
    elif page == "Cek Rute":
        st.markdown('<h1 class="rg-page-title">Cek Risiko Rute & Ruas Jalan</h1>', unsafe_allow_html=True)

        if route_mode == "Rute preset populer":
            r_data = get_route_data(route_name, live_mode=live_mode)
            active_route_label = route_name
        else:
            pts = st.session_state.get("custom_pts", [])
            if st.session_state.get("custom_route_err"):
                st.warning(st.session_state["custom_route_err"])

            if len(pts) < 2:
                step_msg = (
                    "Langkah 1 dari 2: klik titik AWAL ruas jalan di peta Inggris."
                    if len(pts) == 0
                    else f"Langkah 2 dari 2: titik awal tersimpan ({pts[0][0]:.4f}, {pts[0][1]:.4f}). Sekarang klik titik AKHIR ruas jalan."
                )
                st.info(step_msg)
                center = pts[0] if len(pts) == 1 else [52.5, -1.5]
                zoom = 12 if len(pts) == 1 else 6
                cmap = make_gb_map(center, zoom=zoom, min_zoom=6)
                if len(pts) == 1:
                    folium.Marker(pts[0], popup="Awal", icon=folium.Icon(color="green", icon="play")).add_to(cmap)
                c_out = st_folium(
                    cmap, height=480, use_container_width=True,
                    returned_objects=["last_clicked"], key="custom_route_map",
                )
                if c_out and c_out.get("last_clicked"):
                    clk = (round(c_out["last_clicked"]["lat"], 5), round(c_out["last_clicked"]["lng"], 5))
                    if clk != st.session_state.get("last_custom_click"):
                        st.session_state["last_custom_click"] = clk
                        sp_chk = lookup_spatial_context(clk[0], clk[1], spatial_bundle)
                        if not is_in_gb_coverage(clk[0], clk[1], sp_chk):
                            st.session_state["custom_route_err"] = (
                                f"Titik ({clk[0]:.4f}, {clk[1]:.4f}) berada di luar jangkauan data STATS19 UK "
                                f"({sp_chk['nearest_dist_km']:.1f} km dari jalan UK terdekat). Silakan klik daratan Inggris."
                            )
                        else:
                            st.session_state.pop("custom_route_err", None)
                            sn = snap_to_road(clk[0], clk[1], live_mode=live_mode)
                            pt_add = (sn["snapped_lat"], sn["snapped_lon"]) if sn["snap_dist_m"] <= 500 else clk
                            st.session_state["custom_pts"] = pts + [pt_add]
                        st.rerun()
                return

            r_data = get_custom_route(pts[0], pts[1], live_mode=live_mode)
            active_route_label = f"Ruas pilihan ({pts[0][0]:.4f}, {pts[0][1]:.4f} -> {pts[1][0]:.4f}, {pts[1][1]:.4f})"

        coords = r_data["coords"]
        # Maksimal 10 titik merata agar badge bernomor 1..N di peta tetap rapi & tidak menumpuk
        n_sample = min(10, len(coords))
        idxs_s = np.linspace(0, len(coords) - 1, n_sample, dtype=int)
        sample_pts = [coords[k] for k in np.unique(idxs_s)]

        now_uk = datetime.now(ZoneInfo("Europe/London"))
        dow_now = ((now_uk.weekday() + 1) % 7) + 1
        r_hour = 12 if r_light == 1 else 22

        seg_rows = []
        seg_details = []
        for i, (slat, slon) in enumerate(sample_pts):
            sp = lookup_spatial_context(slat, slon, spatial_bundle)
            row_s = build_feature_row(
                slat, slon, sp, sp["road_profile"]["speed_limit"],
                r_wx, r_wx, r_light, r_hour, dow_now, now_uk.month,
                r_veh, r_age, r_cc, r_gender,
            )
            pr = predict_row(row_s, model_bundle)
            ksi_s = round(pr["p_ksi"] * 100, 1)
            lvl_s, _ = risk_level_info(ksi_s, pr["pred_class"])
            area_s = "Urban" if sp["road_profile"]["urban_or_rural_area"] == 1 else "Rural"
            seg_details.append({"row": row_s, "pred": pr, "sp": sp, "lat": slat, "lon": slon, "area": area_s, "level": lvl_s})
            seg_rows.append({
                "Segmen": f"Titik {i+1}",
                "Latitude": round(slat, 4),
                "Longitude": round(slon, 4),
                "Batas_mph": int(sp["road_profile"]["speed_limit"]),
                "Area": area_s,
                "Hotspot_2.5km": "Ya" if sp["is_hotspot_dbscan"] else "Tidak",
                "Jarak_Hotspot_km": round(sp["dist_to_hotspot_km"], 2),
                "Insiden_1km": sp["crash_count_1km"],
                "Level": lvl_s,
                "Prediksi": pr["pred_class"],
                "KSI_pct": ksi_s,
                "Ringan_pct": round(pr["p_slight"] * 100, 1),
                "Serius_pct": round(pr["p_serious"] * 100, 1),
                "Fatal_pct": round(pr["p_fatal"] * 100, 1),
            })
        df_segs = pd.DataFrame(seg_rows)
        worst_idx = int(df_segs["KSI_pct"].idxmax())
        worst = df_segs.loc[worst_idx]

        st.caption(
            f"Rute: **{active_route_label}** | Jalur: **{r_data['source']}** | "
            f"Profil: **{r_veh}, {int(r_age)} th, {r_gender}**"
        )
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Jarak", f"{r_data['distance_km']:.1f} km")
        m2.metric("Estimasi waktu", f"{int(r_data['duration_min'])} menit")
        m3.metric("Rata-rata KSI rute", f"{df_segs['KSI_pct'].mean():.1f}%")
        m4.metric("Segmen paling rawan", f"{worst['Segmen']} ({worst['KSI_pct']:.1f}%)")

        # Pilihan segmen yang sedang disorot (default otomatis ke segmen paling rawan)
        seg_options = list(range(len(df_segs)))
        def _fmt_seg(idx: int) -> str:
            rr = df_segs.loc[idx]
            tag = " — Paling Rawan" if idx == worst_idx else (" — Awal" if idx == 0 else (" — Tujuan" if idx == len(df_segs) - 1 else ""))
            return f"{rr['Segmen']}{tag} ({rr['KSI_pct']:.1f}% KSI • {rr['Level']})"

        route_sig = (active_route_label, len(df_segs), worst_idx)
        if st.session_state.get("route_sel_sig") != route_sig:
            st.session_state["route_sel_sig"] = route_sig
            st.session_state["route_sel_val"] = worst_idx

        cur_sel_default = min(int(st.session_state.get("route_sel_val", worst_idx)), len(df_segs) - 1)
        # Key menyertakan hash skor agar label dropdown (% KSI) selalu segar saat input sidebar berubah
        opts_key = f"route_sel_{active_route_label}_{r_veh}_{r_age}_{r_gender}_{r_cc}_{r_light}_{r_wx}"
        sel_idx = st.selectbox(
            "Pilih titik segmen pada rute untuk melihat detail & alasan risikonya:",
            seg_options,
            index=cur_sel_default,
            format_func=_fmt_seg,
            key=opts_key,
        )
        st.session_state["route_sel_val"] = int(sel_idx)

        # Bangun peta rute dengan fit_bounds rapat & marker bernomor 1..N
        all_lats = [p[0] for p in sample_pts]
        all_lons = [p[1] for p in sample_pts]
        mid_lat, mid_lon = float(np.mean(all_lats)), float(np.mean(all_lons))
        rmap = make_gb_map([mid_lat, mid_lon], zoom=10, min_zoom=6)
        for i in range(len(sample_pts) - 1):
            ksi_seg = max(df_segs.loc[i, "KSI_pct"], df_segs.loc[i + 1, "KSI_pct"])
            pred_seg = df_segs.loc[i, "Prediksi"] if df_segs.loc[i, "KSI_pct"] >= df_segs.loc[i + 1, "KSI_pct"] else df_segs.loc[i + 1, "Prediksi"]
            _, sc = risk_level_info(ksi_seg, pred_seg)
            folium.PolyLine(
                [sample_pts[i], sample_pts[i + 1]], color=sc, weight=6, opacity=0.82,
                tooltip=f"Segmen {i+1} ke {i+2}: KSI {ksi_seg:.1f}%",
            ).add_to(rmap)

        for i, (slat, slon) in enumerate(sample_pts):
            rr = df_segs.loc[i]
            _, mc = risk_level_info(rr["KSI_pct"], rr["Prediksi"])
            is_sel = (i == sel_idx)
            size = 28 if is_sel else 21
            border = "3px solid #202124" if is_sel else "2px solid #FFFFFF"
            z_off = 1000 if is_sel else (500 if i == worst_idx else 100)
            shadow = "0 2px 8px rgba(0,0,0,0.45)" if is_sel else "0 1px 4px rgba(0,0,0,0.32)"
            badge_html = (
                f'<div style="width:{size}px;height:{size}px;border-radius:50%;'
                f'background:{mc};border:{border};box-shadow:{shadow};'
                f'color:#FFFFFF;font-family:sans-serif;font-weight:700;'
                f'font-size:{12 if is_sel else 10}px;display:flex;align-items:center;'
                f'justify-content:center;">{i+1}</div>'
            )
            tag_lbl = " (Awal)" if i == 0 else (" (Tujuan)" if i == len(sample_pts) - 1 else "")
            if i == worst_idx:
                tag_lbl += " [Paling Rawan]"
            tip = (
                f"Titik {i+1}{tag_lbl} | {rr['Level']} | KSI {rr['KSI_pct']:.1f}% "
                f"(Ringan {rr['Ringan_pct']:.1f}%, Serius {rr['Serius_pct']:.1f}%, Fatal {rr['Fatal_pct']:.1f}%) | "
                f"{rr['Batas_mph']} mph {rr['Area']}"
            )
            folium.Marker(
                [slat, slon],
                tooltip=tip,
                popup=folium.Popup(tip, max_width=280),
                icon=folium.DivIcon(
                    html=badge_html,
                    icon_size=(size, size),
                    icon_anchor=(size // 2, size // 2),
                ),
                z_index_offset=z_off,
            ).add_to(rmap)

        rmap.fit_bounds([[min(all_lats), min(all_lons)], [max(all_lats), max(all_lons)]], padding=(28, 28))

        if route_mode == "Rute preset populer":
            st_folium(rmap, height=450, use_container_width=True, returned_objects=[], key=f"route_map_{route_name}")
        else:
            c_out = st_folium(rmap, height=450, use_container_width=True, returned_objects=["last_clicked"], key="custom_route_map_done")
            st.caption("Klik titik baru di peta untuk memulai pemilihan ruas jalan lain, atau tekan Reset titik rute di sidebar.")
            if c_out and c_out.get("last_clicked"):
                clk = (round(c_out["last_clicked"]["lat"], 5), round(c_out["last_clicked"]["lng"], 5))
                if clk != st.session_state.get("last_custom_click"):
                    st.session_state["last_custom_click"] = clk
                    sp_chk = lookup_spatial_context(clk[0], clk[1], spatial_bundle)
                    if is_in_gb_coverage(clk[0], clk[1], sp_chk):
                        sn = snap_to_road(clk[0], clk[1], live_mode=live_mode)
                        pt_add = (sn["snapped_lat"], sn["snapped_lon"]) if sn["snap_dist_m"] <= 500 else clk
                        st.session_state["custom_pts"] = [pt_add]
                        st.session_state.pop("custom_route_err", None)
                        st.rerun()

        st.caption("Angka 1 sampai N pada peta menandai urutan titik segmen; lingkaran berbingkai hitam tebal adalah titik yang sedang ditampilkan detailnya di bawah.")

        tab_det, tab_tbl = st.tabs(["Detail Segmen Terpilih", "Tabel Semua Segmen"])
        with tab_det:
            sd = seg_details[sel_idx]
            rr_sel = df_segs.loc[sel_idx]
            sn_sel = snap_to_road(sd["lat"], sd["lon"], live_mode=live_mode)
            rname_sel = f"{sn_sel['road_name']} • " if sn_sel["road_name"] and sn_sel["snap_dist_m"] <= 500 else ""
            hs_txt = (
                f"Hotspot DBSCAN 2,5 km ({rr_sel['Insiden_1km']} insiden / 1 km, jarak core {rr_sel['Jarak_Hotspot_km']:.2f} km)"
                if rr_sel["Hotspot_2.5km"] == "Ya"
                else f"Di luar hotspot ({rr_sel['Insiden_1km']} insiden / 1 km)"
            )
            st.markdown(
                f'<div class="rg-strip">'
                f'  <span><b>{rr_sel["Segmen"]}</b>: {rname_sel}{sd["lat"]:.4f}, {sd["lon"]:.4f}</span>'
                f'  <span class="rg-strip-sep">|</span>'
                f'  <span>Jalan: <b>{rr_sel["Batas_mph"]} mph, {sd["area"]}</b></span>'
                f'  <span class="rg-strip-sep">|</span>'
                f'  <span>Zona: <b>{hs_txt}</b></span>'
                f'</div>',
                unsafe_allow_html=True,
            )
            cd_card, cd_xai = st.columns([1.0, 1.35], gap="large")
            with cd_card:
                render_risk_card(sd["pred"], uk_avg_ksi)
            with cd_xai:
                st.markdown("#### Faktor Penyebab Risiko pada Segmen Ini")
                render_xai_chart(sd["row"], model_bundle, height=300)

        with tab_tbl:
            st.caption("Keterangan: `Hotspot (2,5 km)` memakai radius klaster DBSCAN `eps = 2,5 km`, sedangkan `Insiden (1 km)` menghitung kejadian tepat dalam radius `1 km`.")
            st.dataframe(
                df_segs.sort_values("KSI_pct", ascending=False),
                width="stretch",
                hide_index=True,
                column_config={
                    "Batas_mph": st.column_config.NumberColumn("Batas (mph)"),
                    "KSI_pct": st.column_config.NumberColumn("KSI (%)", format="%.1f%%"),
                    "Ringan_pct": st.column_config.NumberColumn("Ringan (%)", format="%.1f%%"),
                    "Serius_pct": st.column_config.NumberColumn("Serius (%)", format="%.1f%%"),
                    "Fatal_pct": st.column_config.NumberColumn("Fatal (%)", format="%.1f%%"),
                    "Jarak_Hotspot_km": st.column_config.NumberColumn("Jarak ke Core Hotspot", format="%.2f km"),
                    "Hotspot_2.5km": st.column_config.TextColumn("Hotspot (2,5 km)"),
                    "Insiden_1km": st.column_config.NumberColumn("Insiden (1 km)"),
                },
            )

    # ==================================================================
    # HALAMAN 3: PETA ZONA RAWAN (CLUSTERING)
    # ==================================================================
    elif page == "Peta Zona Rawan":
        st.markdown('<h1 class="rg-page-title">Peta Zona Rawan (Clustering UK 2025)</h1>', unsafe_allow_html=True)
        hs_sum = spatial_bundle["hotspot_summary"]
        km_df = spatial_bundle["kmeans_metrics"]
        db_df = spatial_bundle["dbscan_metrics"]
        bs_df = spatial_bundle["blackspot_sample"]

        sel_db = db_df[
            (db_df["eps_km"] == spatial_bundle["dbscan_eps_km"])
            & (db_df["min_samples"] == spatial_bundle["dbscan_min_samples"])
        ].iloc[0]
        sel_km = km_df[km_df["K"] == bp["kmeans_k"]].iloc[0]

        st.caption(
            f"DBSCAN (Haversine): eps = {spatial_bundle['dbscan_eps_km']} km, "
            f"min_samples = {spatial_bundle['dbscan_min_samples']} | Pembanding K-Means: K = {bp['kmeans_k']}"
        )
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Zona hotspot DBSCAN", f"{len(hs_sum)} klaster")
        k2.metric("Silhouette DBSCAN", f"{sel_db['Silhouette_non_noise']:.3f}")
        k3.metric("Noise / non-hotspot", f"{sel_db['noise_pct']:.1f}%")
        k4.metric("Silhouette K-Means", f"{sel_km['Silhouette']:.3f}")

        fdf = bs_df[bs_df["severity"].isin(sev_filter)].copy()
        if veh_filter == "Melibatkan motor":
            fdf = fdf[fdf["ada_motor"] == 1]
        elif veh_filter == "Melibatkan truk / bus":
            fdf = fdf[fdf["ada_truk_bus"] == 1]
        elif veh_filter == "Melibatkan sepeda":
            fdf = fdf[fdf["ada_sepeda"] == 1]
        if only_hotspot:
            fdf = fdf[fdf["dbscan_cluster"] != -1]

        bmap = make_gb_map([52.8, -1.5], zoom=6, min_zoom=6)
        for r in fdf.head(1500).itertuples():
            col_m = "#D93025" if r.severity == "Fatal" else "#EA580C"
            folium.CircleMarker(
                [r.latitude, r.longitude],
                radius=4 if r.severity == "Fatal" else 2.6,
                color=col_m, fill=True, fill_opacity=0.65, weight=0.5,
                tooltip=f"{r.severity} | {int(r.speed_limit)} mph | Jam {int(r.hour)}:00 | Klaster #{r.dbscan_cluster}",
            ).add_to(bmap)
        st_folium(bmap, height=460, use_container_width=True, returned_objects=[], key="blackspot_map")
        st.caption(f"Menampilkan {min(len(fdf), 1500):,} dari {len(fdf):,} titik KSI sesuai filter (merah = Fatal, oranye = Serious).")

        t_top, t_fig = st.tabs(["Top 10 Zona Hotspot", "Grafik Evaluasi Clustering"])
        with t_top:
            top10_df = hs_sum[
                ["rank", "dbscan_cluster", "jumlah_ksi", "jumlah_fatal", "pct_fatal", "lat_center", "lon_center", "speed_dominan"]
            ].head(10).rename(columns={
                "rank": "Peringkat",
                "dbscan_cluster": "Klaster",
                "jumlah_ksi": "Jumlah KSI",
                "jumlah_fatal": "Jumlah Fatal",
                "pct_fatal": "Fatal (%)",
                "lat_center": "Latitude",
                "lon_center": "Longitude",
                "speed_dominan": "Kecepatan Dominan (mph)",
            })
            st.dataframe(
                top10_df,
                width="stretch",
                hide_index=True,
                column_config={
                    "Fatal (%)": st.column_config.NumberColumn(format="%.2f%%"),
                    "Latitude": st.column_config.NumberColumn(format="%.4f"),
                    "Longitude": st.column_config.NumberColumn(format="%.4f"),
                },
            )
        with t_fig:
            gc1, gc2 = st.columns(2)
            if (IMG_DIR / "01_clustering_elbow_silhouette.png").exists():
                gc1.image(str(IMG_DIR / "01_clustering_elbow_silhouette.png"), caption="Elbow Method dan Silhouette Coefficient")
            if (IMG_DIR / "02_clustering_uk_hotspot_map.png").exists():
                gc2.image(str(IMG_DIR / "02_clustering_uk_hotspot_map.png"), caption="Perbandingan klaster K-Means vs DBSCAN")

    # ==================================================================
    # HALAMAN 4: DATA & AUDIT MODEL (KHUSUS PRESENTASI / EVALUASI)
    # ==================================================================
    else:
        st.markdown('<h1 class="rg-page-title">Data & Audit Model</h1>', unsafe_allow_html=True)
        tm = model_bundle["test_metrics"]
        st.caption(f"Model aktif: **{model_bundle['model_name']}** (kalibrasi probabilitas Out-of-Fold aktif)")

        s1, s2, s3, s4 = st.columns(4)
        s1.metric("Macro F2 (Test)", f"{tm['MacF2']:.3f}")
        s2.metric("PR-AUC KSI (Test)", f"{tm['PR_KSI']:.3f}")
        s3.metric("ROC-AUC OvR (Test)", f"{tm['AUC_OvR']:.3f}")
        s4.metric("Recall Fatal (Test)", f"{tm['RecF']*100:.1f}%")

        if "brier_ksi_raw" in model_bundle and "brier_ksi_cal" in model_bundle:
            st.caption(
                f"Audit kalibrasi Brier Score (KSI): {model_bundle['brier_ksi_raw']:.4f} (sebelum) -> "
                f"**{model_bundle['brier_ksi_cal']:.4f}** (sesudah kalibrasi; makin kecil makin akurat)."
            )

        test_sample = load_test_sample()
        feat_cols = model_bundle["feature_cols"]
        pipe = model_bundle["pipeline"]
        mult = np.array(model_bundle.get("class_multipliers", [1.0, 1.0, 1.0]))
        names = model_bundle["class_names"]

        tab_batch, tab_case, tab_eval = st.tabs(["Prediksi Batch CSV", "Uji Kasus Test Set", "Komparasi 8 Model & Grafik"])

        with tab_batch:
            uploaded = st.file_uploader("Upload file CSV sesuai kolom fitur model", type=["csv"])
            use_sample = st.button("Muat dan prediksi sampel Test Set UK 2025 (500 baris)")
            batch_df = None
            if uploaded is not None:
                batch_df = pd.read_csv(uploaded)
            elif use_sample or st.session_state.get("batch_loaded"):
                st.session_state.batch_loaded = True
                batch_df = test_sample.copy() if test_sample is not None else None

            if batch_df is not None:
                missing_cols = [c for c in feat_cols if c not in batch_df.columns]
                if missing_cols:
                    st.error(f"Kolom wajib kurang: {missing_cols}")
                else:
                    proba = calibrate_proba_matrix(pipe.predict_proba(batch_df[feat_cols]), model_bundle)
                    preds = [names[int(i)] for i in np.argmax(proba * mult, axis=1)]
                    res = batch_df.copy()
                    res["Prediksi"] = preds
                    res["P_KSI_%"] = ((proba[:, 0] + proba[:, 1]) * 100).round(1)
                    res["P_Fatal_%"] = (proba[:, 0] * 100).round(1)
                    res["P_Serious_%"] = (proba[:, 1] * 100).round(1)
                    res["P_Slight_%"] = (proba[:, 2] * 100).round(1)
                    st.success(
                        f"Selesai memprediksi {len(res):,} baris. "
                        f"Rata-rata KSI: {res['P_KSI_%'].mean():.1f}% | Fatal: {res['P_Fatal_%'].mean():.1f}%."
                    )
                    disp = pd.DataFrame({
                        "Prediksi": res["Prediksi"],
                        "P_KSI_%": res["P_KSI_%"],
                        "P_Fatal_%": res["P_Fatal_%"],
                        "P_Serious_%": res["P_Serious_%"],
                        "P_Slight_%": res["P_Slight_%"],
                        "Kecepatan (mph)": res["speed_limit"],
                        "Area": res["urban_or_rural_area"].map({1: "Urban", 2: "Rural"}).fillna("Lainnya"),
                    })
                    if "collision_severity" in res.columns:
                        disp["Aktual_2025"] = res["collision_severity"].map({1: "Fatal", 2: "Serious", 3: "Slight"}).fillna("?")
                    st.dataframe(
                        disp.head(25),
                        width="stretch",
                        hide_index=True,
                        column_config={
                            "P_KSI_%": st.column_config.NumberColumn("KSI (%)", format="%.1f%%"),
                            "P_Fatal_%": st.column_config.NumberColumn("Fatal (%)", format="%.1f%%"),
                            "P_Serious_%": st.column_config.NumberColumn("Serius (%)", format="%.1f%%"),
                            "P_Slight_%": st.column_config.NumberColumn("Ringan (%)", format="%.1f%%"),
                        },
                    )
                    st.download_button(
                        "Unduh hasil prediksi (.csv)",
                        data=res.to_csv(index=False).encode("utf-8"),
                        file_name="roadguard_batch_predictions.csv",
                        mime="text/csv",
                    )

        with tab_case:
            if test_sample is not None:
                idx_live = st.slider("Pilih nomor kasus uji (0–499)", 0, len(test_sample) - 1, 0)
                one_df = test_sample.iloc[[idx_live]]
                pr = calibrate_proba_matrix(pipe.predict_proba(one_df[feat_cols]), model_bundle)[0]
                p_lbl = names[int(np.argmax(pr * mult))]
                actual_map = {1: "Fatal", 2: "Serious", 3: "Slight"}
                act_lbl = actual_map.get(int(one_df["collision_severity"].iloc[0]), "?")
                st.write(
                    f"Lokasi: `({one_df['latitude'].iloc[0]:.4f}, {one_df['longitude'].iloc[0]:.4f})` | "
                    f"Kecepatan: `{int(one_df['speed_limit'].iloc[0])} mph` | Jam: `{int(one_df['hour'].iloc[0])}:00`"
                )
                la, lb, lc = st.columns(3)
                la.metric("Aktual 2025", act_lbl)
                lb.metric("Prediksi model", p_lbl)
                lc.metric("Skor KSI", f"{(pr[0]+pr[1])*100:.1f}%")
                if p_lbl == act_lbl:
                    st.success("Prediksi model sesuai dengan kejadian aktual.")
                else:
                    st.warning("Prediksi berbeda dari kelas aktual; lihat probabilitas per kelas di bawah.")
                st.write(
                    f"Ringan: `{pr[2]*100:.1f}%` | Serius: `{pr[1]*100:.1f}%` | Fatal: `{pr[0]*100:.1f}%`"
                )

        with tab_eval:
            st.markdown("#### Komparasi 8 kandidat model (Stratified 5-Fold CV)")
            cv_df = pd.DataFrame(model_bundle["cv_summary"])
            st.dataframe(
                cv_df[["Model", "Acc", "MacF1", "MacF2", "RecF", "RecS", "PR_Mac", "PR_KSI", "AUC_OvR", "AUC_KSI", "MCC", "Latency_ms_1k"]].round(4),
                width="stretch", hide_index=True,
            )
            st.markdown("#### Grafik evaluasi dan ablation study")
            g_files = [
                ("03_komparasi_8_model_cv.png", "Komparasi 8 kandidat model (5-Fold CV)"),
                ("04_hyperparameter_tuning.png", "Kurva tuning hyperparameter"),
                ("05_ablation_study.png", "4 uji ablation study (fitur, top-K, imbalance, ensemble)"),
                ("06_confusion_matrix_final.png", "Confusion matrix 3x3: default vs terbaik"),
                ("07_roc_pr_curves_final.png", "Kurva ROC-AUC dan PR-AUC (test set)"),
                ("08_feature_importance_final.png", "Top 15 permutation feature importance"),
            ]
            cols_g = st.columns(2)
            for i, (fn, cap) in enumerate(g_files):
                fp = IMG_DIR / fn
                if fp.exists():
                    cols_g[i % 2].image(str(fp), caption=cap)


if __name__ == "__main__":
    main()
