from io import BytesIO
import pandas as pd
import streamlit as st
import plotly.express as px
import qrcode

st.set_page_config(
    page_title="Trợ lý dinh dưỡng học đường",
    page_icon="🥗",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# CSS tối ưu riêng cho Mobile & Safari iOS (chống auto-zoom 16px, safe-area, touch target >= 44px, nav ngang)
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"], [data-testid="stAppViewContainer"] {
    font-family: 'Be Vietnam Pro', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
    -webkit-text-size-adjust: 100%;
    -webkit-tap-highlight-color: transparent;
}

.stApp, [data-testid="stAppViewContainer"] {
    background: #e9eef3 !important;
    color: #0f2537 !important;
}

.block-container {
    max-width: 1180px !important;
    padding-top: calc(1rem + env(safe-area-inset-top)) !important;
    padding-bottom: calc(2.5rem + env(safe-area-inset-bottom)) !important;
    padding-left: max(1rem, env(safe-area-inset-left)) !important;
    padding-right: max(1rem, env(safe-area-inset-right)) !important;
}

section[data-testid="stSidebar"], button[data-testid="collapsedControl"] {
    display: none !important;
}

/* Chống Safari iOS tự động zoom khi chạm vào ô nhập liệu (bắt buộc >= 16px) */
input, textarea, select,
div[data-baseweb="input"] input,
div[data-baseweb="select"] > div {
    font-size: 16px !important;
    min-height: 44px !important;
}

button[data-testid="stNumberInputStepDown"],
button[data-testid="stNumberInputStepUp"] {
    min-width: 44px !important;
    min-height: 44px !important;
}

.hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(125deg, #0b3b75 0%, #1d63b8 60%, #2b82e6 100%) !important;
    padding: 1.35rem 1.4rem !important;
    border-radius: 20px !important;
    color: #ffffff !important;
    margin-bottom: 0.9rem !important;
    box-shadow: 0 10px 24px rgba(29, 99, 184, 0.2) !important;
}
.hero h1 {
    color: #ffffff !important;
    font-weight: 800 !important;
    font-size: clamp(1.38rem, 5.2vw, 2.15rem) !important;
    line-height: 1.25 !important;
    margin: 0.45rem 0 0.25rem 0 !important;
}
.hero p {
    color: #e0f2fe !important;
    margin: 0 !important;
    font-size: 0.92rem !important;
    line-height: 1.45 !important;
}
.tag {
    display: inline-block;
    padding: 0.26rem 0.68rem;
    border: 1px solid rgba(255, 255, 255, 0.45);
    background: rgba(255, 255, 255, 0.18);
    border-radius: 999px;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.02em;
}
.tag-alt {
    display: inline-block;
    margin-left: 0.35rem;
    padding: 0.26rem 0.65rem;
    border: 1px solid rgba(186, 230, 253, 0.6);
    background: rgba(11, 59, 117, 0.35);
    border-radius: 999px;
    font-size: 0.7rem;
    font-weight: 700;
    color: #e0f2fe;
}

div[data-testid="stRadio"] > div[role="radiogroup"] {
    display: flex !important;
    flex-direction: row !important;
    flex-wrap: wrap !important;
    gap: 0.45rem !important;
    background: #ffffff !important;
    padding: 0.45rem !important;
    border-radius: 16px !important;
    border: 1px solid #d2dce6 !important;
    box-shadow: 0 4px 12px rgba(15, 37, 55, 0.05) !important;
    margin-bottom: 0.8rem !important;
}
div[data-testid="stRadio"] > div[role="radiogroup"] > label {
    flex: 1 1 calc(50% - 0.45rem) !important;
    justify-content: center !important;
    text-align: center !important;
    min-height: 44px !important;
    margin: 0 !important;
    padding: 0.5rem 0.65rem !important;
    border-radius: 12px !important;
    background: #f1f5f9 !important;
    border: 1px solid transparent !important;
    font-weight: 700 !important;
    font-size: 0.86rem !important;
    color: #1e3a5f !important;
    transition: all 0.15s ease !important;
}
div[data-testid="stRadio"] > div[role="radiogroup"] > label > div:first-child {
    display: none !important;
}
div[data-testid="stRadio"] > div[role="radiogroup"] > label:has(input:checked) {
    background: linear-gradient(135deg, #14543f 0%, #0d3b2c 100%) !important;
    color: #ffffff !important;
    box-shadow: 0 4px 10px rgba(20, 84, 63, 0.25) !important;
}

@media (min-width: 768px) {
    div[data-testid="stRadio"] > div[role="radiogroup"] > label {
        flex: 1 1 0% !important;
        font-size: 0.94rem !important;
    }
}

.section {
    font-size: clamp(1.2rem, 4.2vw, 1.45rem) !important;
    font-weight: 800 !important;
    color: #0c4a6e !important;
    margin: 0.35rem 0 0.15rem 0 !important;
}
.sub {
    color: #4b5d6e !important;
    margin-bottom: 0.95rem !important;
    font-size: 0.92rem !important;
    line-height: 1.45 !important;
}

.card {
    background: #ffffff !important;
    border: 1px solid #d2dce6 !important;
    border-top: 4px solid #2563eb !important;
    border-radius: 16px !important;
    padding: 1rem 1.1rem !important;
    margin-bottom: 0.6rem !important;
    height: 100% !important;
    box-shadow: 0 4px 12px rgba(15, 37, 55, 0.05) !important;
}
.card h3 {
    color: #0c4a6e !important;
    font-size: 1rem !important;
    font-weight: 700 !important;
    margin: 0 0 0.35rem 0 !important;
}
.card p {
    color: #475b6e !important;
    margin: 0 !important;
    font-size: 0.9rem !important;
    line-height: 1.5 !important;
}

div[data-testid="stMetric"] {
    background: #ffffff !important;
    border: 1px solid #d2dce6 !important;
    border-left: 5px solid #1d63b8 !important;
    padding: 0.85rem 1rem !important;
    border-radius: 14px !important;
    box-shadow: 0 3px 10px rgba(15, 37, 55, 0.04) !important;
    margin-bottom: 0.45rem !important;
}
div[data-testid="stMetricValue"] {
    color: #0c4a6e !important;
    font-weight: 800 !important;
    font-size: clamp(1.35rem, 5vw, 1.75rem) !important;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff !important;
    border: 1px solid #d2dce6 !important;
    border-radius: 16px !important;
    padding: 0.85rem !important;
    box-shadow: 0 4px 12px rgba(15, 37, 55, 0.04) !important;
}

.stButton > button, .stDownloadButton > button, [data-testid="stFormSubmitButton"] > button {
    border-radius: 12px !important;
    font-weight: 700 !important;
    font-size: 0.96rem !important;
    min-height: 48px !important;
    padding: 0.6rem 1rem !important;
    transition: transform 0.12s ease !important;
}
.stButton > button:active, [data-testid="stFormSubmitButton"] > button:active {
    transform: scale(0.98);
}
[data-testid="stFormSubmitButton"] > button,
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #124e96 0%, #2563eb 100%) !important;
    color: #ffffff !important;
    border: none !important;
    box-shadow: 0 6px 16px rgba(37, 99, 235, 0.25) !important;
}

div[data-baseweb="slider"] div[role="slider"] {
    width: 24px !important;
    height: 24px !important;
}

div[data-testid="stExpander"] summary {
    min-height: 46px !important;
    display: flex !important;
    align-items: center !important;
    font-weight: 600 !important;
}
button[data-baseweb="tab"] {
    min-height: 44px !important;
    font-size: 0.88rem !important;
    font-weight: 700 !important;
    padding: 0.5rem 0.75rem !important;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #d2dce6 !important;
    border-radius: 14px !important;
    overflow-x: auto !important;
    -webkit-overflow-scrolling: touch !important;
}

[data-testid="stFileUploader"] section {
    background: #f8fbff !important;
    border: 2px dashed #93c5fd !important;
    border-radius: 14px !important;
    padding: 1rem !important;
}

/* Khung hiển thị ảnh QR căn giữa, bo góc và có viền trắng dễ quét trên camera iPhone */
div[data-testid="stImage"] {
    display: flex !important;
    justify-content: center !important;
}
div[data-testid="stImage"] img {
    border-radius: 14px !important;
    border: 2px solid #d2dce6 !important;
    background: #ffffff !important;
    padding: 6px !important;
}

.footer {
    text-align: center;
    color: #526373;
    font-size: 0.82rem;
    line-height: 1.5;
    padding: 0.8rem 0.5rem 0.5rem 0.5rem;
}
</style>
""", unsafe_allow_html=True)

# Các hằng số và quy tắc xử lí được giữ nguyên hoàn toàn.
COL_ID = "Mã HS"
COL_HEIGHT = "Chiều cao (cm)"
COL_WEIGHT = "Cân nặng (kg)"
COL_VEG = "Số ngày ăn rau xanh, rau quả (ngày/tuần)"
COL_COMBINED = "Số lần sử dụng thức ăn nhanh và đồ uống có đường (lần/tuần)"
REQUIRED_COLUMNS = [COL_ID, COL_HEIGHT, COL_WEIGHT, COL_VEG, COL_COMBINED]
VEG_TARGET_DAYS, COMBINED_MAX_TIMES = 5, 1
VALID_RANGES = {COL_HEIGHT:(100,220), COL_WEIGHT:(20,150), COL_VEG:(0,7), COL_COMBINED:(0,30)}

def calculate_bmi(weight_kg, height_cm):
    if pd.isna(weight_kg) or pd.isna(height_cm) or height_cm <= 0 or weight_kg <= 0:
        return None
    return round(weight_kg / ((height_cm / 100) ** 2), 1)

def validate_record(row):
    values = [row.get(c) for c in REQUIRED_COLUMNS]
    if all(pd.isna(v) or str(v).strip()=="" for v in values):
        return "Chưa nhập dữ liệu"
    for col in REQUIRED_COLUMNS:
        value = row.get(col)
        if pd.isna(value) or str(value).strip()=="":
            return "Thiếu dữ liệu"
    for col,(low,high) in VALID_RANGES.items():
        try: value=float(row[col])
        except (TypeError,ValueError): return "Kiểm tra lại giá trị"
        if value < low or value > high: return "Kiểm tra lại giá trị"
    for col in [COL_VEG,COL_COMBINED]:
        if not float(row[col]).is_integer(): return "Kiểm tra lại giá trị"
    return "Hợp lệ"

def score_habit(veg_days, combined_times):
    if pd.isna(veg_days) or pd.isna(combined_times):
        return None,None,None,"Chưa đủ dữ liệu để tính điểm"
    vp=1 if veg_days>=VEG_TARGET_DAYS else 0
    cp=1 if combined_times<=COMBINED_MAX_TIMES else 0
    total=vp+cp
    group="Thói quen tương đối tích cực" if total==2 else "Cần cải thiện thói quen"
    return vp,cp,total,group

def prepare_dataframe(raw_df):
    missing=[c for c in REQUIRED_COLUMNS if c not in raw_df.columns]
    if missing: raise ValueError("Thiếu cột bắt buộc: "+", ".join(missing))
    df=raw_df[REQUIRED_COLUMNS].copy()
    df[COL_ID]=df[COL_ID].astype("string").str.strip()
    for col in [COL_HEIGHT,COL_WEIGHT,COL_VEG,COL_COMBINED]:
        df[col]=pd.to_numeric(df[col],errors="coerce")
    df["BMI (tham khảo)"]=df.apply(lambda r:calculate_bmi(r[COL_WEIGHT],r[COL_HEIGHT]),axis=1)
    df["Kiểm tra dữ liệu"]=df.apply(validate_record,axis=1)
    scored=df.apply(lambda r:score_habit(r[COL_VEG],r[COL_COMBINED]),axis=1)
    df["Điểm rau xanh"]=[x[0] for x in scored]
    df["Điểm tiêu chí gộp"]=[x[1] for x in scored]
    df["Tổng điểm thói quen"]=[x[2] for x in scored]
    df["Nhóm thói quen"]=[x[3] for x in scored]
    def bmi_group(v):
        if pd.isna(v): return "Chưa có BMI"
        if v<16: return "Nhóm BMI minh họa 1"
        if v<20: return "Nhóm BMI minh họa 2"
        return "Nhóm BMI minh họa 3"
    df["Nhóm BMI minh họa"]=df["BMI (tham khảo)"].apply(bmi_group)
    return df

def make_csv_download(df):
    return df.to_csv(index=False).encode("utf-8-sig")

def read_uploaded_file(uploaded_file):
    name=uploaded_file.name.lower()
    if name.endswith(".csv"): return pd.read_csv(uploaded_file)
    if name.endswith(".xlsx"):
        return pd.read_excel(uploaded_file,sheet_name="Du_lieu_khao_sat",header=3)
    if name.endswith(".xls"): return pd.read_excel(uploaded_file,header=3)
    raise ValueError("Chỉ hỗ trợ tệp .csv, .xlsx hoặc .xls.")

def generate_qr_png(payload: str, fill_color: str = "#0f2537") -> bytes:
    """Tạo ảnh PNG mã QR cục bộ với độ sửa lỗi cao để camera iPhone nhận diện nhanh."""
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=2,
    )
    qr.add_data(payload)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fill_color, back_color="#ffffff")
    buf = BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()

def heading(title, subtitle):
    st.markdown(f'<div class="section">{title}</div><div class="sub">{subtitle}</div>',unsafe_allow_html=True)

def user_guide(steps):
    with st.expander("📖 Hướng dẫn sử dụng trang này"):
        for idx, step in enumerate(steps, start=1):
            st.markdown(f"{idx}. {step}")

# Header & Thanh điều hướng ngang tối ưu cho ngón cái trên iOS
st.markdown(
    '<div class="hero">'
    '<span class="tag">DỰ ÁN STEM · NHÓM A</span>'
    '<span class="tag-alt">MOBILE & IOS</span>'
    '<h1>🥗 Trợ lý dinh dưỡng học đường</h1>'
    '<p>Từ dữ liệu khảo sát đến những lựa chọn dinh dưỡng tích cực mỗi ngày.</p>'
    '</div>',
    unsafe_allow_html=True
)

page = st.radio(
    "Điều hướng",
    ["🏠 Tổng quan", "🧮 Tính cá nhân", "📊 Khảo sát", "📚 Kiến thức"],
    horizontal=True,
    label_visibility="collapsed"
)

if page == "🏠 Tổng quan":
    heading("Khám phá ứng dụng", "Công cụ học tập giúp biến dữ liệu khảo sát thành thông tin dễ hiểu.")
    user_guide([
        "Nắm nhanh mục tiêu học tập của dự án qua 3 thẻ chức năng và hai tiêu chí quy ước.",
        "Chạm vào các thẻ điều hướng phía trên (**🧮 Tính cá nhân**, **📊 Khảo sát**, **📚 Kiến thức**) để chuyển nhanh giữa các tính năng.",
        "Dùng **Mã QR mở nhanh trên điện thoại** bên dưới để chia sẻ đường dẫn ứng dụng cho bạn bè quét bằng Camera iPhone."
    ])
    a, b, c = st.columns(3)
    for col, icon, title, desc in [
        (a, "🧾", "Nhập dữ liệu", "Nhập thử thông tin cá nhân hoặc tải bảng khảo sát Excel/CSV từ điện thoại."),
        (b, "📊", "Phân tích dữ liệu", "Kiểm tra dữ liệu, tổng hợp nhóm thói quen và trực quan hóa kết quả."),
        (c, "🌱", "Lan tỏa thông điệp", "Tham khảo gợi ý tích cực về rau xanh, rau quả và lựa chọn đồ ăn, thức uống.")
    ]:
        with col:
            st.markdown(f'<div class="card"><h3>{icon} {title}</h3><p>{desc}</p></div>', unsafe_allow_html=True)

    st.markdown("### Hai tiêu chí học tập của dự án")
    x, y = st.columns(2)
    x.metric("Rau xanh, rau quả", "≥ 5 ngày/tuần")
    y.metric("Thức ăn nhanh + đồ uống có đường", "≤ 1 lần/tuần")
    st.success("Tổng điểm 0–2 là quy ước thực hành xử lí dữ liệu, không phải thang đo sức khỏe.")
    st.markdown("**Quy trình:** 1. Nhập dữ liệu → 2. Kiểm tra → 3. Xem thống kê, biểu đồ → 4. Tải kết quả.")

    # Khối QR Code chia sẻ ứng dụng
    st.markdown("### 📱 Mã QR chia sẻ ứng dụng")
    with st.container(border=True):
        st.caption("Nhập đường dẫn (URL) sau khi triển khai lên Streamlit Cloud để tạo mã QR cho các bạn quét bằng Camera iPhone/Safari.")
        q_left, q_right = st.columns([1.4, 1])
        with q_left:
            app_url = st.text_input(
                "Đường dẫn ứng dụng (URL)",
                value="https://share.streamlit.io/",
                placeholder="Dán link web của nhóm tại đây..."
            )
            clean_url = app_url.strip() or "https://share.streamlit.io/"
            qr_app_bytes = generate_qr_png(clean_url, fill_color="#0b3b75")
            st.download_button(
                "⬇️ Tải ảnh QR mở ứng dụng (PNG)",
                data=qr_app_bytes,
                file_name="qr_tro_ly_dinh_duong.png",
                mime="image/png",
                use_container_width=True
            )
        with q_right:
            st.image(qr_app_bytes, caption="Quét bằng Camera iPhone để mở trên Safari", width=190)

elif page == "🧮 Tính cá nhân":
    heading("Tính toán cá nhân", "Thực hành công thức và quy tắc tính điểm của dự án.")
    user_guide([
        "Nhập chiều cao, cân nặng và tần suất thói quen ăn uống rồi bấm **✨ Tính kết quả** để xem BMI tham khảo, điểm quy ước 0–2 và mã QR lưu kết quả.",
        "Kéo thanh trượt ở **Giả lập thay đổi thói quen** để xem điểm biến đổi trực tiếp.",
        "Bấm lưu **Kịch bản A** và **Kịch bản B** để đặt hai phương án thói quen và so sánh mức chênh lệch điểm."
    ])
    st.warning("BMI ở trẻ em và vị thành niên cần được diễn giải theo tuổi và giới bởi người có chuyên môn. Kết quả chỉ phục vụ học tập.")
    with st.container(border=True):
        with st.form("personal_form"):
            st.markdown("#### Thông tin đầu vào")
            l, r = st.columns(2)
            with l:
                height = st.number_input("Chiều cao (cm)", 100.0, 220.0, 155.0, 0.5)
                weight = st.number_input("Cân nặng (kg)", 20.0, 150.0, 48.0, 0.5)
            with r:
                veg = st.number_input("Số ngày ăn rau xanh, rau quả (ngày/tuần)", 0, 7, 5, 1)
                combined = st.number_input("Số lần dùng thức ăn nhanh & đồ uống có đường (lần/tuần)", 0, 30, 1, 1)
            submitted = st.form_submit_button("✨ Tính kết quả", type="primary", use_container_width=True)

    if submitted:
        bmi = calculate_bmi(weight, height)
        vp, cp, total, group = score_habit(veg, combined)
        st.markdown("#### Kết quả tính toán")
        m1, m2, m3 = st.columns(3)
        m1.metric("BMI tham khảo", bmi)
        m2.metric("Tổng điểm thói quen", f"{total}/2")
        m3.metric("Kết quả theo quy ước", "Tương đối tích cực" if total == 2 else "Cần cải thiện")
        with st.container(border=True):
            st.markdown("**Chi tiết tiêu chí**")
            q, w = st.columns(2)
            q.write(f"🥬 Điểm rau xanh/rau quả: **{vp}/1**")
            w.write(f"🥤 Điểm tiêu chí gộp: **{cp}/1**")
        if veg < VEG_TARGET_DAYS:
            st.info("Gợi ý: Có thể bổ sung rau xanh và rau quả đa dạng trong các bữa ăn.")
        if combined > COMBINED_MAX_TIMES:
            st.info("Gợi ý: Thử giảm tần suất thức ăn nhanh/đồ uống có đường; ưu tiên nước lọc.")
        if total == 2:
            st.success("Thông điệp: Tiếp tục duy trì lựa chọn ăn uống đa dạng và cân bằng.")

        # Mã QR tóm tắt kết quả ẩn danh (không chứa thông tin định danh cá nhân)
        with st.expander("📲 Mã QR tóm tắt kết quả học tập (ẩn danh)"):
            qr_summary_text = (
                f"Tro ly dinh duong hoc duong (Nhom A)\n"
                f"- BMI tham khao: {bmi}\n"
                f"- Rau xanh/qua: {int(veg)} ngay/tuan ({vp}/1 diem)\n"
                f"- Thuc an nhanh & do uong co duong: {int(combined)} lan/tuan ({cp}/1 diem)\n"
                f"- Tong diem quy uoc: {total}/2 ({group})\n"
                f"*Chi mang tinh tham khao hoc tap."
            )
            qr_res_bytes = generate_qr_png(qr_summary_text, fill_color="#14543f")
            qr_c1, qr_c2 = st.columns([1, 1.4])
            with qr_c1:
                st.image(qr_res_bytes, caption="Quét để lưu ghi chú kết quả", width=180)
            with qr_c2:
                st.write("Mã QR chỉ chứa số liệu tổng hợp ẩn danh để bạn lưu nhanh vào Ghi chú trên iPhone, không lưu họ tên hay dữ liệu cá nhân.")
                st.download_button(
                    "⬇️ Tải ảnh QR kết quả (PNG)",
                    data=qr_res_bytes,
                    file_name="qr_ket_qua_ca_nhan.png",
                    mime="image/png",
                    use_container_width=True
                )

        st.caption("Không dùng kết quả để đánh giá hoặc so sánh cá nhân. Xem thêm bảng tham chiếu BMI Việt Nam ở mục Kiến thức.")

    # Phòng thí nghiệm giả lập thay đổi thói quen (What-if Slider)
    st.markdown("#### 🧪 Giả lập thay đổi thói quen")
    with st.container(border=True):
        st.caption("Kéo thanh trượt để thử thay đổi tần suất thói quen và quan sát điểm quy ước (0–2) biến đổi theo thời gian thực.")
        s1, s2 = st.columns(2)
        with s1:
            sim_veg = st.slider("Giả lập số ngày ăn rau xanh, rau quả (ngày/tuần)", 0, 7, int(veg), 1)
        with s2:
            sim_combined = st.slider("Giả lập số lần thức ăn nhanh & đồ uống có đường (lần/tuần)", 0, 10, min(int(combined), 10), 1)
        sim_vp, sim_cp, sim_total, sim_group = score_habit(sim_veg, sim_combined)
        sm1, sm2, sm3 = st.columns(3)
        sm1.metric("Điểm rau giả lập", f"{sim_vp}/1", delta=f"Mốc ≥ {VEG_TARGET_DAYS} ngày")
        sm2.metric("Điểm tiêu chí gộp giả lập", f"{sim_cp}/1", delta=f"Mốc ≤ {COMBINED_MAX_TIMES} lần")
        sm3.metric("Tổng điểm quy ước giả lập", f"{sim_total}/2", delta=sim_group)
        st.info("**Quy ước điểm vs. Sức khỏe thực tế:** Điểm 0–2 chỉ phản ánh mức khớp với hai ngưỡng quy ước thực hành dữ liệu của dự án, không phải chẩn đoán y khoa.")

    # So sánh 2 kịch bản thói quen
    if "scenario_a" not in st.session_state:
        st.session_state["scenario_a"] = {"veg": int(veg), "combined": int(combined)}
    if "scenario_b" not in st.session_state:
        st.session_state["scenario_b"] = {"veg": 6, "combined": 1}

    st.markdown("#### ⚖️ So sánh 2 kịch bản (A vs. B)")
    with st.container(border=True):
        st.caption("Lưu các mức từ thanh trượt giả lập phía trên vào Kịch bản A và Kịch bản B để đối chiếu.")
        b1, b2 = st.columns(2)
        with b1:
            if st.button("📌 Lưu vào Kịch bản A (Hiện tại)", use_container_width=True):
                st.session_state["scenario_a"] = {"veg": int(sim_veg), "combined": int(sim_combined)}
        with b2:
            if st.button("🎯 Lưu vào Kịch bản B (Điều chỉnh)", use_container_width=True):
                st.session_state["scenario_b"] = {"veg": int(sim_veg), "combined": int(sim_combined)}

        sc_a = st.session_state["scenario_a"]
        sc_b = st.session_state["scenario_b"]
        vp_a, cp_a, total_a, group_a = score_habit(sc_a["veg"], sc_a["combined"])
        vp_b, cp_b, total_b, group_b = score_habit(sc_b["veg"], sc_b["combined"])
        diff_total = total_b - total_a

        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown(f"""
            <div class="card">
                <h3>📌 Kịch bản A (Hiện tại)</h3>
                <p>🥬 Ăn rau xanh/rau quả: <b>{sc_a['veg']} ngày/tuần</b> ({vp_a}/1 điểm)<br>
                🥤 Thức ăn nhanh & đồ uống có đường: <b>{sc_a['combined']} lần/tuần</b> ({cp_a}/1 điểm)<br>
                📊 Tổng điểm quy ước: <b>{total_a}/2</b> · <i>{group_a}</i></p>
            </div>
            """, unsafe_allow_html=True)
        with col_b:
            st.markdown(f"""
            <div class="card">
                <h3>🎯 Kịch bản B (Điều chỉnh)</h3>
                <p>🥬 Ăn rau xanh/rau quả: <b>{sc_b['veg']} ngày/tuần</b> ({vp_b}/1 điểm)<br>
                🥤 Thức ăn nhanh & đồ uống có đường: <b>{sc_b['combined']} lần/tuần</b> ({cp_b}/1 điểm)<br>
                📊 Tổng điểm quy ước: <b>{total_b}/2</b> · <i>{group_b}</i></p>
            </div>
            """, unsafe_allow_html=True)

        tips = []
        if sc_b["veg"] < VEG_TARGET_DAYS:
            tips.append(f"tăng thêm ít nhất {VEG_TARGET_DAYS - sc_b['veg']} ngày ăn rau/tuần để chạm mốc quy ước {VEG_TARGET_DAYS} ngày")
        if sc_b["combined"] > COMBINED_MAX_TIMES:
            tips.append(f"giảm bớt {sc_b['combined'] - COMBINED_MAX_TIMES} lần dùng thức ăn nhanh/đồ uống có đường để đạt mốc ≤ {COMBINED_MAX_TIMES} lần/tuần")

        delta_text = f"+{diff_total}" if diff_total > 0 else str(diff_total)
        summary_msg = f"**Đối chiếu Kịch bản B so với A:** Chênh lệch **{delta_text} điểm** quy ước ({total_a}/2 → {total_b}/2)."
        if tips:
            summary_msg += " Gợi ý điều chỉnh thêm ở Kịch bản B: " + "; ".join(tips) + "."
        else:
            summary_msg += " Kịch bản B đã đạt đủ cả 2 tiêu chí quy ước học tập của dự án."
        st.info(summary_msg)

elif page == "📊 Khảo sát":
    heading("Phân tích dữ liệu khảo sát", "Tải dữ liệu từ Tệp (Files) trên iPhone, kiểm tra chất lượng và xem biểu đồ.")
    user_guide([
        "Chuẩn bị tệp `.csv` (hàng 1 là tên cột) hoặc `.xlsx`/`.xls` (sheet `Du_lieu_khao_sat`, tiêu đề ở dòng 4) có đủ 5 cột bắt buộc.",
        "Chạm **Browse files** để chọn tệp từ ứng dụng Tệp (Files) hoặc iCloud Drive trên iPhone.",
        "Bấm **⬇️ Tải kết quả đã xử lí (CSV)** để lưu bảng kết quả về máy."
    ])
    with st.container(border=True):
        st.markdown("#### 📂 Tải dữ liệu khảo sát")
        st.caption("Excel: đọc sheet Du_lieu_khao_sat, tiêu đề ở dòng 4. CSV: hàng đầu tiên là tên cột.")
        uploaded = st.file_uploader("Chọn tệp Excel hoặc CSV", type=["xlsx", "xls", "csv"])
    if uploaded is not None:
        try:
            result = prepare_dataframe(read_uploaded_file(uploaded))
            st.success("Đã đọc tệp thành công. Hãy kiểm tra trạng thái dữ liệu trước khi diễn giải.")
            valid = result[result["Kiểm tra dữ liệu"] == "Hợp lệ"].copy()
            missing = int((result["Kiểm tra dữ liệu"] == "Thiếu dữ liệu").sum())
            invalid = int((result["Kiểm tra dữ liệu"] == "Kiểm tra lại giá trị").sum())
            empty = int((result["Kiểm tra dữ liệu"] == "Chưa nhập dữ liệu").sum())
            st.markdown("#### Chất lượng dữ liệu")
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Tổng bản ghi", len(result))
            m2.metric("Hợp lệ", len(valid))
            m3.metric("Thiếu dữ liệu", missing)
            m4.metric("Cần kiểm tra", invalid + empty)
            with st.expander("Xem bảng dữ liệu đã xử lí (vuốt ngang để xem đủ cột)"):
                st.dataframe(result, use_container_width=True, hide_index=True)
            if not valid.empty:
                scored = valid[valid["Tổng điểm thói quen"].notna()].copy()
                counts = scored["Nhóm thói quen"].value_counts().rename_axis("Nhóm").reset_index(name="Số học sinh")
                st.markdown("#### Kết quả thống kê")
                left, right = st.columns([1, 1.5])
                with left:
                    st.markdown("**Tổng hợp theo nhóm**")
                    st.dataframe(counts, use_container_width=True, hide_index=True)
                with right:
                    fig = px.bar(
                        counts, x="Nhóm", y="Số học sinh", color="Nhóm",
                        title="Phân bố bản ghi theo nhóm thói quen",
                        color_discrete_sequence=["#1d63b8", "#7db6f5"]
                    )
                    fig.update_layout(
                        plot_bgcolor="white",
                        paper_bgcolor="white",
                        font=dict(family="Be Vietnam Pro, -apple-system, sans-serif", color="#0f2537", size=12),
                        showlegend=False,
                        margin=dict(l=10, r=10, t=50, b=10),
                        height=320
                    )
                    fig.update_yaxes(gridcolor="#e2effc", title=None)
                    fig.update_xaxes(title=None)
                    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False, "staticPlot": False})
                veg_sum = valid.groupby("Nhóm thói quen", dropna=False)[COL_VEG].sum().reset_index(name="Tổng ngày ăn rau")
                st.markdown("#### Tổng số ngày ăn rau theo nhóm")
                st.dataframe(veg_sum, use_container_width=True, hide_index=True)
                with st.expander("Bảng chéo minh họa"):
                    cross = pd.crosstab(scored["Nhóm thói quen"], scored["Nhóm BMI minh họa"], margins=False)
                    st.dataframe(cross, use_container_width=True)
                    st.caption("Chỉ mô tả phân bố cùng xuất hiện, không chứng minh quan hệ nhân quả.")
            else:
                st.warning("Chưa có dòng dữ liệu hợp lệ để thống kê.")
            st.download_button(
                "⬇️ Tải kết quả đã xử lí (CSV)",
                make_csv_download(result),
                "ket_qua_nhom_A.csv",
                "text/csv",
                use_container_width=True
            )
        except Exception as exc:
            st.error(f"Không thể xử lí tệp: {exc}")
            st.caption("Kiểm tra tên sheet, hàng tiêu đề, tên cột và định dạng dữ liệu.")
    else:
        st.info("Chưa tải tệp. Hãy chọn bảng khảo sát Excel hoặc CSV mẫu của Nhóm A.")

elif page == "📚 Kiến thức":
    heading("Kiến thức & sử dụng có trách nhiệm", "Hiểu công thức, giới hạn dữ liệu và vai trò AI trong quá trình phát triển.")
    user_guide([
        "Chạm lần lượt 3 thẻ **Công thức**, **Vai trò AI** và **An toàn** để xem cách tính toán và nguyên tắc sử dụng dữ liệu.",
        "Đối chiếu bảng tham chiếu BMI Việt Nam và lưu ý riêng cho lứa tuổi học đường.",
        "Tuân thủ quy tắc không thu thập thông tin định danh cá nhân."
    ])
    t1, t2, t3 = st.tabs(["Công thức", "Vai trò AI", "An toàn"])
    with t1:
        st.markdown("#### Công thức minh họa")
        st.code(
            "BMI = cân nặng (kg) / (chiều cao (m) ** 2)\n"
            "Điểm rau = 1 nếu số ngày ăn rau >= 5; ngược lại = 0\n"
            "Điểm tiêu chí gộp = 1 nếu số lần <= 1; ngược lại = 0\n"
            "Tổng điểm = điểm rau + điểm tiêu chí gộp",
            language="python"
        )
        st.info("Các ngưỡng 5 ngày và 1 lần là quy ước học tập, không phải tiêu chuẩn y tế.")

        st.markdown("#### Tiêu chuẩn BMI tham khảo tại Việt Nam")
        st.write("**1. Người trưởng thành (≥ 18 tuổi — tham chiếu ngưỡng châu Á - Thái Bình Dương / VN):**")
        bmi_vn_df = pd.DataFrame({
            "Phân loại": ["Thiếu cân / Gầy", "Bình thường", "Thừa cân", "Béo phì"],
            "Ngưỡng BMI VN": ["< 18.5", "18.5 – 22.9", "23.0 – 24.9", "≥ 25.0"],
            "Ghi chú": [
                "Cần đánh giá thêm chế độ ăn và sức khỏe tổng quát",
                "Khoảng tham chiếu phổ biến cho người trưởng thành",
                "Thường được gọi là tiền béo phì trong tài liệu khu vực",
                "Có thể chia mức độ theo hướng dẫn chuyên môn y tế"
            ]
        })
        st.dataframe(bmi_vn_df, use_container_width=True, hide_index=True)
        st.write("**2. Trẻ em và vị thành niên (< 18–19 tuổi, lứa tuổi học đường):** Không áp dụng ngưỡng cố định của người lớn; cần diễn giải theo **tuổi và giới** (như đường chuẩn tăng trưởng WHO theo tuổi/giới) bởi người có chuyên môn.")
    with t2:
        st.write("AI hỗ trợ gợi ý giao diện, tạo bản nháp mã, giải thích câu lệnh và hỗ trợ tìm lỗi trong giai đoạn phát triển.")
        st.success("Khi chạy, ứng dụng tính toán bằng Python theo quy tắc đã lập trình; không gọi API AI.")
    with t3:
        st.write("- Không dùng BMI hoặc điểm 0–2 để chẩn đoán, xếp loại hay gắn nhãn học sinh.")
        st.write("- BMI trẻ em/vị thành niên cần diễn giải theo tuổi và giới bởi người có chuyên môn.")
        st.write("- Không nhập họ tên, số điện thoại, địa chỉ hoặc dữ liệu nhận dạng cá nhân.")
        st.write("- Chỉ dùng dữ liệu khảo sát khi đã được phép; lưu trữ và chia sẻ có trách nhiệm.")
        st.write("- Dữ liệu mô phỏng phải được ghi rõ là dữ liệu mô phỏng.")
        st.write("- Thống kê mô tả không chứng minh quan hệ nguyên nhân – kết quả.")
        st.warning("Ứng dụng là sản phẩm học tập, không thay thế tư vấn y tế.")

st.divider()
st.markdown(
    '<div class="footer">🥗 <b>Dữ liệu vì sức khỏe học đường</b> · Sản phẩm STEM học tập của Nhóm A<br>'
    'Dữ liệu trung thực · Xử lí đúng · Truyền thông có trách nhiệm</div>',
    unsafe_allow_html=True
)
