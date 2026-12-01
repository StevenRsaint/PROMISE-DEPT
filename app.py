import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date, timedelta
from database import (
    init_db, get_products, add_product, update_product, delete_product,
    create_sale, get_sales, get_sale_number, get_sale_items, delete_sale, add_expense, get_expenses,
    add_stock_movement, get_stock_movements, get_dashboard_data,
)

st.set_page_config(
    page_title="PROMISE DEPT. | Business",
    page_icon="assets/promise_dept_logo.webp",
    layout="wide",
    initial_sidebar_state="expanded",
)
init_db()

# ── PROMISE DEPT. / BLACK + CHAMPAGNE ────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');
:root {
  --pd-bg:#090909; --pd-side:#0c0c0c; --pd-card:#151515; --pd-card2:#1b1a18;
  --pd-line:rgba(211,190,158,.17); --pd-gold:#c8ad83; --pd-gold2:#dfc7a4;
  --pd-white:#f5f1e9; --pd-muted:#a49d92; --pd-dim:#777168;
}
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp {
  background:
    radial-gradient(ellipse at 85% 0%, rgba(200,173,131,.10), transparent 30%),
    radial-gradient(ellipse at 10% 100%, rgba(200,173,131,.045), transparent 35%),
    var(--pd-bg);
  color:var(--pd-white);
}
[data-testid="stHeader"] { background:rgba(9,9,9,.92); }
[data-testid="stToolbar"] { right:1rem; }
[data-testid="stSidebar"] {
  background:linear-gradient(180deg,#080808 0%,#10100f 100%);
  border-right:1px solid var(--pd-line);
}
[data-testid="stSidebar"] > div:first-child { padding:1.2rem .95rem 1rem; }
[data-testid="stSidebar"] img {
  border:1px solid rgba(200,173,131,.23); border-radius:13px;
  margin-bottom:.65rem;
}
.pd-side-brand { padding:.2rem .45rem .3rem; }
.pd-side-subtitle { color:#777168; font-size:.61rem; letter-spacing:.12em; font-weight:600; }
.pd-side-rule { height:1px; background:linear-gradient(90deg,rgba(200,173,131,.35),rgba(200,173,131,0)); margin:1.35rem 0 1.15rem; }
.pd-side-section { color:#c8ad83; font-size:.61rem; letter-spacing:.2em; font-weight:800; }
.pd-side-footer { display:flex; align-items:center; gap:.7rem; margin-top:2rem; padding:1rem .45rem .35rem; border-top:1px solid rgba(200,173,131,.14); }
.pd-side-footer-mark { width:31px;height:31px;display:flex;align-items:center;justify-content:center;border:1px solid rgba(200,173,131,.35);border-radius:9px;color:#d8bf99;font-family:Georgia,serif;font-size:1rem; }
.pd-side-footer-title { color:#d8d0c4;font-size:.65rem;letter-spacing:.13em;font-weight:700; }
.pd-side-footer-caption { color:#716b62;font-size:.52rem;letter-spacing:.055em;margin-top:3px; }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
  color:var(--pd-muted); letter-spacing:.13em; font-size:.66rem;
}
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] { display:none; }
/* Navegación editorial: sin radios ni puntos, con iconos tipográficos */
[data-testid="stSidebar"] [role="radiogroup"] {
  display:flex; flex-direction:column; gap:.34rem;
}
[data-testid="stSidebar"] [role="radiogroup"] label {
  position:relative; display:flex; align-items:center; min-height:48px;
  border:1px solid transparent; border-radius:12px; padding:.62rem .82rem .62rem 1rem;
  background:transparent; transition:background .22s ease,border-color .22s ease,transform .22s ease;
}
[data-testid="stSidebar"] [role="radiogroup"] label:hover {
  background:rgba(200,173,131,.065); border-color:rgba(200,173,131,.13);
  transform:translateX(2px);
}
/* Oculta por completo el círculo de selección predeterminado de Streamlit */
[data-testid="stSidebar"] [role="radiogroup"] label > div:first-child {
  display:none!important;
}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
  background:linear-gradient(100deg,rgba(200,173,131,.16),rgba(200,173,131,.035));
  border-color:rgba(200,173,131,.28);
  box-shadow:inset 2px 0 0 #c8ad83, 0 5px 18px rgba(0,0,0,.12);
}
[data-testid="stSidebar"] [role="radiogroup"] label p {
  color:#d8d2c8!important; font-size:.88rem!important; font-weight:550!important;
  letter-spacing:.005em!important; margin:0!important;
}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) p {
  color:#e3cba7!important; font-weight:700!important;
}
[data-testid="stSidebar"] [role="radiogroup"] input { display:none!important; }
.main .block-container { padding-top:1.45rem; padding-bottom:3rem; max-width:1600px; }
h1,h2,h3,h4 { font-family:'Manrope',sans-serif!important; color:var(--pd-white)!important; letter-spacing:-.035em; }
h1 { font-size:2rem!important; font-weight:750!important; }
h2 { font-size:1.35rem!important; font-weight:700!important; }
h3 { font-size:1.02rem!important; font-weight:650!important; }
p,label,span { color:inherit; }
[data-testid="stCaptionContainer"] p { color:var(--pd-muted)!important; }
.pd-topline { display:flex; align-items:center; justify-content:space-between; gap:1rem; margin:0 0 1.1rem; }
.pd-eyebrow { color:var(--pd-gold); font-size:.67rem; letter-spacing:.19em; font-weight:700; }
.pd-profile { display:flex; align-items:center; gap:.7rem; padding:.35rem .7rem; border:1px solid var(--pd-line); border-radius:999px; background:rgba(24,23,21,.82); }
.pd-avatar { width:34px;height:34px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:linear-gradient(145deg,#ddc7a4,#927653);color:#15120e;font-weight:800;font-size:.85rem; }
.pd-name { color:#f5f1e9;font-size:.78rem;font-weight:700;line-height:1.1; }
.pd-role { color:var(--pd-gold)!important;font-size:.58rem;letter-spacing:.16em;line-height:1.4; }
.pd-kicker { color:var(--pd-muted);font-size:.76rem;margin-top:-.45rem;margin-bottom:1.15rem; }
[data-testid="stMetric"] {
  background:linear-gradient(145deg,rgba(29,28,26,.98),rgba(18,18,18,.98));
  border:1px solid var(--pd-line); border-radius:15px; padding:17px 18px;
  box-shadow:0 12px 30px rgba(0,0,0,.18); min-height:118px;
  transition:transform .2s ease,border-color .2s ease;
}
[data-testid="stMetric"]:hover { transform:translateY(-2px);border-color:rgba(200,173,131,.43); }
[data-testid="stMetricLabel"] p { color:#aaa398!important;font-size:.75rem!important; }
[data-testid="stMetricValue"] { color:#f5f1e9!important;font-family:'Manrope',sans-serif;font-weight:750; }
[data-testid="stMetricDelta"] { color:var(--pd-gold)!important; }
div[data-testid="stForm"],div[data-testid="stExpander"],[data-testid="stVerticalBlockBorderWrapper"] {
  background:rgba(20,20,19,.9); border:1px solid var(--pd-line); border-radius:14px;
}
[data-testid="stExpander"] summary { color:var(--pd-white); }
.stButton>button,.stFormSubmitButton>button {
  border-radius:10px;border:1px solid rgba(200,173,131,.45);
  background:var(--pd-gold);color:#111;font-weight:700;min-height:2.55rem;
  transition:all .18s ease;
}
.stButton>button:hover,.stFormSubmitButton>button:hover {
  background:var(--pd-gold2);border-color:var(--pd-gold2);color:#080808;transform:translateY(-1px);
}
.stButton>button[kind="secondary"] { background:#20201e;color:#eee8de;border-color:#403a32; }
input,textarea,[data-baseweb="select"]>div {
  background-color:#20201f!important;color:#f2eee7!important;border-color:#49443b!important;
}
[data-testid="stDataFrame"],[data-testid="stTable"] {
  border:1px solid var(--pd-line);border-radius:12px;overflow:hidden;background:#151515;
}
hr { border-color:rgba(200,173,131,.18)!important; }
[data-testid="stAlert"] { border-radius:12px; }
footer { visibility:hidden; }
@keyframes pdRise { from{opacity:0;transform:translateY(9px)} to{opacity:1;transform:translateY(0)} }
.main .block-container { animation:pdRise .38s ease-out both; }
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms!important;transition-duration:.01ms!important}}
</style>
""", unsafe_allow_html=True)

def cop(value):
    try:
        return "$" + f"{float(value):,.0f}".replace(",", ".")
    except (TypeError, ValueError):
        return "$0"

def section_header(title, subtitle=None):
    st.title(title)
    if subtitle:
        st.markdown(f'<div class="pd-kicker">{subtitle}</div>', unsafe_allow_html=True)

with st.sidebar:
    st.image("assets/promise_dept_logo.webp", use_container_width=True)
    st.markdown("""
    <div class="pd-side-brand">
      <div class="pd-side-subtitle">BUSINESS MANAGEMENT SYSTEM</div>
      <div class="pd-side-rule"></div>
      <div class="pd-side-section">GESTIÓN GENERAL</div>
    </div>
    """, unsafe_allow_html=True)
    nav_items = {
        "⌂   Inicio": "Resumen",
        "↗   Ventas": "Ventas",
        "▤   Inventario": "Inventario",
        "◇   Gastos": "Gastos",
        "▥   Estadísticas": "Estadísticas",
    }
    selected_nav = st.radio("NAVEGACIÓN", list(nav_items.keys()), label_visibility="collapsed")
    page = nav_items[selected_nav]
    st.markdown("""
    <div class="pd-side-footer">
      <div class="pd-side-footer-mark">P.</div>
      <div><div class="pd-side-footer-title">PROMISE DEPT.</div>
      <div class="pd-side-footer-caption">SISTEMA LOCAL · DATOS EN ESTE EQUIPO</div></div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="pd-topline">
  <div class="pd-eyebrow">PROMISE DEPT. &nbsp; / &nbsp; BUSINESS MANAGEMENT</div>
  <div class="pd-profile">
    <div class="pd-avatar">SR</div>
    <div><div class="pd-name">Steven Ramos</div><div class="pd-role">CEO</div></div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── DASHBOARD ────────────────────────────────────────────────────────────────
if page == "Resumen":
    section_header("Dashboard", "Resumen ejecutivo · Rendimiento del negocio")
    today = date.today()
    month_start = today.replace(day=1)
    data = get_dashboard_data(month_start.isoformat(), today.isoformat())
    products = get_products()
    month_sales = get_sales(month_start.isoformat(), today.isoformat())
    expenses = get_expenses(month_start.isoformat(), today.isoformat())
    revenue = float(data["revenue"] or 0)
    cost = float(data["cost"] or 0)
    expense_total = float(data["expenses"] or 0)
    profit = revenue - cost - expense_total
    units_sold = int(data["units"] or 0)
    low_stock = products[products["stock"] <= products["min_stock"]] if not products.empty else pd.DataFrame()

    st.caption(f"Este mes · {month_start.strftime('%d %b %Y')} — {today.strftime('%d %b %Y')}")
    k1,k2,k3,k4 = st.columns(4)
    k1.metric("Ingresos del mes", cop(revenue))
    k2.metric("Órdenes registradas", len(month_sales))
    k3.metric("Unidades vendidas", f"{units_sold:,}".replace(",", "."))
    k4.metric("Utilidad estimada", cop(profit))
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    left, right = st.columns([1.75,1], gap="large")
    with left:
        st.subheader("Revenue overview")
        st.caption("Evolución de ingresos · últimos 6 meses")
        # Construir siempre seis meses consecutivos. Los meses sin ventas valen cero,
        # así el gráfico conserva varios puntos y la línea nunca desaparece por tener
        # una sola venta o concentrarse todas las órdenes en el mismo mes.
        month_starts = pd.date_range(
            end=pd.Timestamp(today.replace(day=1)), periods=6, freq="MS"
        )
        first_month = month_starts[0].date().isoformat()
        sales_6m = get_sales(first_month, today.isoformat())

        monthly_sales = pd.Series(dtype="float64")
        if not sales_6m.empty:
            sales_6m["sale_date"] = pd.to_datetime(sales_6m["sale_date"], errors="coerce")
            sales_6m = sales_6m.dropna(subset=["sale_date"])
            if not sales_6m.empty:
                sales_6m["month_key"] = sales_6m["sale_date"].dt.to_period("M")
                monthly_sales = sales_6m.groupby("month_key")["total"].sum()

        month_keys = month_starts.to_period("M")
        values = [float(monthly_sales.get(month, 0) or 0) for month in month_keys]
        month_labels = [month.strftime("%b %Y") for month in month_starts]
        monthly = pd.DataFrame({"Mes": month_labels, "Ingresos": values})

        fig = px.line(monthly, x="Mes", y="Ingresos", markers=True)
        fig.update_traces(
            mode="lines+markers",
            line=dict(color="#c8ad83", width=3, shape="spline"),
            marker=dict(size=8, color="#c8ad83", line=dict(color="#0b0b0c", width=2)),
            fill="tozeroy",
            fillcolor="rgba(200,173,131,.10)",
            connectgaps=True,
            hovertemplate="%{x}<br>$%{y:,.0f}<extra></extra>",
        )
        max_value = max(values) if values else 0
        y_top = max(max_value * 1.18, 1000)
        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#c9c1b5", family="DM Sans"),
            margin=dict(l=8, r=8, t=12, b=8),
            height=310,
            showlegend=False,
            xaxis_title=None,
            yaxis_title=None,
            hovermode="x unified",
            yaxis=dict(
                range=[0, y_top],
                rangemode="tozero",
                tickprefix="$",
                tickformat=",.0f",
                gridcolor="rgba(200,173,131,.10)",
                zeroline=False,
                nticks=5,
            ),
            xaxis=dict(showgrid=False, zeroline=False, type="category"),
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar":False})

    with right:
        st.subheader("Product overview")
        st.caption("Estado actual del inventario")
        total_products = len(products)
        total_units = int(products["stock"].sum()) if not products.empty else 0
        low_count = len(low_stock)
        st.metric("Productos registrados", total_products)
        st.metric("Unidades disponibles", f"{total_units:,}".replace(",", "."))
        st.metric("Stock bajo", low_count)
        if low_count:
            st.warning("Hay productos que necesitan reposición.")
            st.dataframe(low_stock[["name","stock","min_stock"]].rename(
                columns={"name":"Producto","stock":"Disponible","min_stock":"Mínimo"}),
                hide_index=True,use_container_width=True)

    lower_left, lower_right = st.columns([1.2,1], gap="large")
    with lower_left:
        st.subheader("Productos con más salidas")
        movements = get_stock_movements()
        if not movements.empty and "movement_type" in movements.columns:
            sold = movements[movements["movement_type"]=="Venta"]
            if not sold.empty:
                best = sold.groupby("product_name",as_index=False)["quantity"].sum().sort_values("quantity",ascending=False).head(5)
                best = best.rename(columns={"product_name":"Producto","quantity":"Unidades vendidas"})
                st.dataframe(best,hide_index=True,use_container_width=True)
            else:
                st.caption("El ranking aparecerá después de registrar ventas.")
        else:
            st.caption("El ranking aparecerá después de registrar ventas.")
    with lower_right:
        st.subheader("Ventas recientes")
        recent = get_sales((today-timedelta(days=30)).isoformat(),today.isoformat())
        if not recent.empty:
            recent = recent.head(5).copy()
            recent["sale_date"] = pd.to_datetime(recent["sale_date"]).dt.strftime("%d/%m/%Y")
            recent = recent.rename(columns={"id":"Orden","sale_date":"Fecha","customer":"Cliente","total":"Total"})
            recent["Total"] = recent["Total"].map(cop)
            st.dataframe(recent[["Orden","Fecha","Cliente","Total"]],hide_index=True,use_container_width=True)
        else:
            st.caption("Todavía no hay órdenes recientes.")

    st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)
    st.subheader("Resumen financiero")
    f1,f2,f3 = st.columns(3)
    f1.metric("Costo de productos vendidos",cop(cost))
    f2.metric("Gastos registrados",cop(expense_total))
    f3.metric("Margen después de costos y gastos",cop(profit))
    st.caption("La utilidad estimada descuenta el costo de los productos vendidos y los gastos registrados. No incluye impuestos u otros costos no registrados.")

# ── INVENTORY ────────────────────────────────────────────────────────────────
elif page == "Inventario":
    section_header("Inventario", "Catálogo, existencias y control de productos")
    products = get_products()
    total_units = int(products["stock"].sum()) if not products.empty else 0
    low_stock = int((products["stock"] <= products["min_stock"]).sum()) if not products.empty else 0
    a,b,c = st.columns(3)
    a.metric("Referencias",len(products))
    b.metric("Unidades disponibles",f"{total_units:,}".replace(",","."))
    c.metric("Referencias con stock bajo",low_stock)

    with st.expander("＋  Agregar producto", expanded=False):
        with st.form("add_product",clear_on_submit=True):
            x1,x2,x3 = st.columns(3)
            name=x1.text_input("Nombre del producto *")
            sku=x2.text_input("Código / SKU")
            category=x3.text_input("Categoría")
            x4,x5,x6=st.columns(3)
            price=x4.number_input("Precio de venta (COP)",min_value=0,step=1000)
            purchase=x5.number_input("Costo unitario (COP)",min_value=0,step=1000)
            stock=x6.number_input("Stock inicial",min_value=0,step=1)
            minimum=st.number_input("Avisarme cuando el stock llegue a",min_value=0,value=2,step=1)
            if st.form_submit_button("Guardar producto",type="primary"):
                if not name.strip():
                    st.error("El nombre del producto es obligatorio.")
                else:
                    try:
                        add_product(name.strip(),sku.strip(),category.strip(),price,purchase,int(stock),int(minimum))
                        st.success("Producto guardado.")
                        st.rerun()
                    except Exception as e:
                        st.error(f"No se pudo guardar. Verifica que el SKU no esté repetido. Detalle: {e}")

    if not products.empty:
        search=st.text_input("Buscar producto",placeholder="Escribe el nombre o SKU...")
        view=products.copy()
        if search:
            view=view[
                view["name"].str.contains(search,case=False,na=False) |
                view["sku"].fillna("").str.contains(search,case=False,na=False)
            ]
        st.dataframe(view.rename(columns={
            "name":"Producto","sku":"SKU","category":"Categoría","price":"Precio",
            "cost":"Costo","stock":"Stock","min_stock":"Stock mínimo"
        })[["Producto","SKU","Categoría","Precio","Costo","Stock","Stock mínimo"]].style.format(
            {"Precio":lambda x:cop(x),"Costo":lambda x:cop(x)}),
            hide_index=True,use_container_width=True)

        st.subheader("Editar producto")
        selected=st.selectbox("Selecciona un producto",products["id"].tolist(),
            format_func=lambda x:products.loc[products.id==x,"name"].iloc[0])
        p=products[products.id==selected].iloc[0]
        st.caption(f"Existencias actuales: **{int(p['stock'])} unidades**")
        with st.form("edit_product"):
            x1,x2,x3=st.columns(3)
            new_name=x1.text_input("Nombre",p["name"])
            new_sku=x2.text_input("SKU",p["sku"] or "")
            new_category=x3.text_input("Categoría",p["category"] or "")
            x4,x5,x6=st.columns(3)
            new_price=x4.number_input("Precio de venta",min_value=0,value=int(p["price"]),step=1000)
            new_cost=x5.number_input("Costo unitario",min_value=0,value=int(p["cost"]),step=1000)
            new_min=x6.number_input("Stock mínimo",min_value=0,value=int(p["min_stock"]),step=1)
            new_stock=st.number_input("Stock actual (unidades)",min_value=0,value=int(p["stock"]),step=1,
                help="Actualiza las existencias actuales del producto.")
            if st.form_submit_button("Guardar cambios"):
                try:
                    update_product(selected,new_name,new_sku,new_category,new_price,new_cost,new_min,int(new_stock))
                    st.success("Producto actualizado.")
                    st.rerun()
                except Exception as e:
                    st.error(f"No se pudo actualizar el producto: {e}")
        if st.button("Eliminar producto seleccionado",type="secondary"):
            try:
                delete_product(selected)
                st.success("Producto eliminado.")
                st.rerun()
            except Exception as e:
                st.error(str(e))
    else:
        st.info("Aún no hay productos registrados.")

# ── SALES ────────────────────────────────────────────────────────────────────
elif page == "Ventas":
    section_header("Ventas", "Registro de órdenes y seguimiento comercial")
    sale_success_message = st.session_state.pop("sale_success_message", None)
    if sale_success_message:
        st.success(sale_success_message)
    products = get_products()
    if products.empty:
        st.warning("Primero registra productos en Inventario.")
    else:
        available = products[products.stock > 0].copy()
        if available.empty:
            st.warning("No hay productos con existencias disponibles.")
        else:
            st.subheader("Registrar nueva venta")
            sale_date = st.date_input("Fecha de venta", value=date.today(), key="new_sale_date")
            customer = st.text_input("Nombre del cliente (opcional)", key="new_sale_customer")
            payment = st.selectbox("Método de pago", ["Efectivo", "Transferencia", "Nequi", "Daviplata", "Tarjeta", "Otro"], key="new_sale_payment")

            selected_ids = st.multiselect(
                "Productos",
                available.id.tolist(),
                format_func=lambda x: f"{available.loc[available.id == x, 'name'].iloc[0]} · Disponible: {int(available.loc[available.id == x, 'stock'].iloc[0])}",
                key="new_sale_products",
                help="Puedes seleccionar varios productos. Al elegirlos aparecerá un campo para indicar cuántas unidades compra el cliente."
            )

            items = []
            if selected_ids:
                st.markdown("**Cantidades y precios**")
                for pid in selected_ids:
                    p = available[available.id == pid].iloc[0]
                    c1, c2, c3 = st.columns([2, 1, 1])
                    c1.markdown(f"**{p['name']}**  \n<small style='color:#aaa398'>Disponible: {int(p['stock'])} unidades</small>", unsafe_allow_html=True)
                    qty = c2.number_input(
                        "Cantidad", min_value=1, max_value=int(p["stock"]), value=1,
                        step=1, key=f"qty_sale_{int(pid)}"
                    )
                    c3.markdown(f"**{cop(p['price'])}**  \n<small style='color:#aaa398'>Precio unitario</small>", unsafe_allow_html=True)
                    items.append({"product_id": int(pid), "quantity": int(qty), "unit_price": float(p["price"])})

                estimated_total = sum(item["quantity"] * item["unit_price"] for item in items)
                st.markdown(f"<div style='text-align:right;padding:.65rem 0;color:#d8bf99;font-size:1.05rem;font-weight:700'>TOTAL DE LA VENTA&nbsp;&nbsp; {cop(estimated_total)}</div>", unsafe_allow_html=True)

            if st.button("Guardar venta", type="primary", disabled=not bool(items), key="save_sale_button"):
                try:
                    sale_id = create_sale(sale_date.isoformat(), customer, payment, items)
                    for pid in selected_ids:
                        st.session_state.pop(f"qty_sale_{int(pid)}", None)
                    st.session_state.pop("new_sale_products", None)
                    sale_number = get_sale_number(sale_id)
                    st.session_state["sale_success_message"] = (
                        f"Venta #{sale_number} registrada correctamente. El inventario fue actualizado."
                    )
                    st.rerun()
                except Exception as e:
                    st.error(f"No se pudo registrar la venta: {e}")

    st.divider()
    st.subheader("Historial de ventas")
    f1, f2 = st.columns(2)
    from_date = f1.date_input("Desde", value=date.today().replace(day=1), key="sales_from")
    to_date = f2.date_input("Hasta", value=date.today(), key="sales_to")
    if from_date > to_date:
        st.error("La fecha inicial no puede ser posterior a la fecha final.")
        history = pd.DataFrame()
    else:
        history = get_sales(from_date.isoformat(), to_date.isoformat())

    if not history.empty:
        history_display = history.copy()
        history_display["sale_date"] = pd.to_datetime(history_display["sale_date"]).dt.strftime("%d/%m/%Y")
        display = history_display.rename(columns={"sale_number": "N.º", "sale_date": "Fecha", "customer": "Cliente", "payment_method": "Pago", "total": "Total", "cost_total": "Costo"})
        st.dataframe(display[["N.º", "Fecha", "Cliente", "Pago", "Total", "Costo"]].style.format(
            {"Total": lambda x: cop(x), "Costo": lambda x: cop(x)}), hide_index=True, use_container_width=True)

        sale_numbers = dict(zip(history["id"].astype(int), history["sale_number"].astype(int)))
        sale_choice = st.selectbox(
            "Ver detalle de venta", history["id"].astype(int).tolist(),
            format_func=lambda x: f"Venta #{sale_numbers.get(int(x), int(x))}",
            key="sale_detail_choice"
        )
        selected_sale_number = sale_numbers.get(int(sale_choice), int(sale_choice))
        detail = get_sale_items(sale_choice)
        if not detail.empty:
            st.dataframe(detail.rename(columns={"product_name": "Producto", "quantity": "Cantidad", "unit_price": "Precio unitario", "line_total": "Subtotal"}).style.format(
                {"Precio unitario": lambda x: cop(x), "Subtotal": lambda x: cop(x)}), hide_index=True, use_container_width=True)

        with st.expander("Eliminar una venta", expanded=False):
            st.warning("Esta acción elimina la venta del historial y revierte sus unidades al inventario. No se puede deshacer.")
            confirm_delete = st.checkbox(f"Confirmo que deseo eliminar la venta #{selected_sale_number}", key=f"confirm_delete_sale_{sale_choice}")
            if st.button("Eliminar venta seleccionada", type="secondary", disabled=not confirm_delete, key=f"delete_sale_{sale_choice}"):
                try:
                    delete_sale(int(sale_choice))
                    st.session_state["sale_success_message"] = (
                        f"Venta #{selected_sale_number} eliminada. Las unidades fueron devueltas al inventario."
                    )
                    st.rerun()
                except Exception as e:
                    st.error(f"No se pudo eliminar la venta: {e}")
    else:
        st.info("No hay ventas en este periodo.")

# ── EXPENSES ─────────────────────────────────────────────────────────────────
elif page == "Gastos":
    section_header("Gastos", "Control de egresos y costos operativos")
    with st.form("expense_form",clear_on_submit=True):
        a,b=st.columns(2)
        expense_date=a.date_input("Fecha",value=date.today())
        amount=b.number_input("Valor (COP)",min_value=0,step=1000)
        description=st.text_input("Concepto del gasto")
        category=st.selectbox("Categoría",["Transporte","Publicidad","Empaque","Comisiones","Servicios","Otros"])
        if st.form_submit_button("Guardar gasto",type="primary"):
            if amount<=0 or not description.strip():
                st.error("Ingresa un concepto y un valor mayor que cero.")
            else:
                add_expense(expense_date.isoformat(),description.strip(),category,amount)
                st.success("Gasto registrado.")
                st.rerun()
    st.divider()
    st.subheader("Historial de gastos")
    expenses=get_expenses((date.today()-timedelta(days=365)).isoformat(),date.today().isoformat())
    if not expenses.empty:
        display=expenses.rename(columns={"expense_date":"Fecha","description":"Concepto",
            "category":"Categoría","amount":"Valor"})
        st.dataframe(display.style.format({"Valor":lambda x:cop(x)}),hide_index=True,use_container_width=True)
        st.metric("Total de gastos del último año",cop(expenses["amount"].sum()))
    else:
        st.info("Todavía no hay gastos registrados.")

# ── STATISTICS ───────────────────────────────────────────────────────────────
elif page == "Estadísticas":
    section_header("Estadísticas", "Análisis comercial · resultados y comportamiento del negocio")

    today = date.today()
    default_from = today.replace(month=1, day=1)
    sf1, sf2 = st.columns(2)
    stats_from = sf1.date_input("Desde", value=default_from, key="stats_from")
    stats_to = sf2.date_input("Hasta", value=today, key="stats_to")

    if stats_from > stats_to:
        st.error("La fecha inicial no puede ser posterior a la fecha final.")
    else:
        start_s, end_s = stats_from.isoformat(), stats_to.isoformat()
        sales = get_sales(start_s, end_s)
        expenses = get_expenses(start_s, end_s)

        revenue = float(sales["total"].sum()) if not sales.empty else 0.0
        cost_total = float(sales["cost_total"].sum()) if not sales.empty else 0.0
        expense_total = float(expenses["amount"].sum()) if not expenses.empty else 0.0
        profit = revenue - cost_total - expense_total
        orders = len(sales)
        units = 0
        item_rows = []
        if not sales.empty:
            for _, sale in sales.iterrows():
                detail = get_sale_items(int(sale["id"]))
                if not detail.empty:
                    detail = detail.copy()
                    detail["sale_id"] = int(sale["id"])
                    detail["sale_date"] = sale["sale_date"]
                    detail["payment_method"] = sale.get("payment_method", "Otro")
                    item_rows.append(detail)
            if item_rows:
                items_df = pd.concat(item_rows, ignore_index=True)
                units = int(items_df["quantity"].sum())
            else:
                items_df = pd.DataFrame(columns=["product_name", "quantity", "unit_price", "line_total", "sale_id", "sale_date", "payment_method"])
        else:
            items_df = pd.DataFrame(columns=["product_name", "quantity", "unit_price", "line_total", "sale_id", "sale_date", "payment_method"])

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Ingresos", cop(revenue))
        m2.metric("Órdenes", f"{orders:,}".replace(",", "."))
        m3.metric("Unidades vendidas", f"{units:,}".replace(",", "."))
        m4.metric("Utilidad estimada", cop(profit))

        st.divider()
        st.subheader("Evolución financiera")
        st.caption("Ingresos, costo de productos y utilidad por mes dentro del periodo seleccionado.")
        month_range = pd.period_range(stats_from.replace(day=1), stats_to, freq="M")
        monthly_rows = []
        for month in month_range:
            month_start = month.start_time.date().isoformat()
            month_end = min(month.end_time.date(), stats_to).isoformat()
            month_sales = get_sales(max(month_start, start_s), min(month_end, end_s))
            month_expenses = get_expenses(max(month_start, start_s), min(month_end, end_s))
            month_revenue = float(month_sales["total"].sum()) if not month_sales.empty else 0.0
            month_cost = float(month_sales["cost_total"].sum()) if not month_sales.empty else 0.0
            month_expense = float(month_expenses["amount"].sum()) if not month_expenses.empty else 0.0
            monthly_rows.append({
                "Mes": month.strftime("%b %Y"),
                "Ingresos": month_revenue,
                "Costo de productos": month_cost,
                "Gastos": month_expense,
                "Utilidad": month_revenue - month_cost - month_expense,
            })
        monthly_df = pd.DataFrame(monthly_rows)
        if not monthly_df.empty:
            line_df = monthly_df.melt(id_vars="Mes", value_vars=["Ingresos", "Costo de productos", "Utilidad"], var_name="Concepto", value_name="Valor")
            line_fig = px.line(line_df, x="Mes", y="Valor", color="Concepto", markers=True)
            line_fig.update_traces(line=dict(width=3), marker=dict(size=7))
            line_fig.update_layout(
                template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#c9c1b5", family="DM Sans"), margin=dict(l=8,r=8,t=15,b=8), height=350,
                legend_title=None, hovermode="x unified", xaxis_title=None, yaxis_title=None,
                yaxis=dict(tickprefix="$", tickformat=",.0f", gridcolor="rgba(200,173,131,.10)")
            )
            # Paleta de marca: champagne, gris cálido y marfil.
            for trace, color in zip(line_fig.data, ["#c8ad83", "#8f887e", "#f1e7d7"]):
                trace.line.color = color
                trace.marker.color = color
            st.plotly_chart(line_fig, use_container_width=True, config={"displayModeBar": False})

        left_stats, right_stats = st.columns(2, gap="large")
        with left_stats:
            st.subheader("Productos más vendidos")
            if not items_df.empty:
                product_rank = items_df.groupby("product_name", as_index=False).agg(
                    Unidades=("quantity", "sum"), Ingresos=("line_total", "sum")
                ).sort_values(["Unidades", "Ingresos"], ascending=False).head(10)
                bar_fig = px.bar(product_rank.sort_values("Unidades"), x="Unidades", y="product_name", orientation="h", text="Unidades")
                bar_fig.update_traces(marker_color="#c8ad83", textposition="outside", cliponaxis=False)
                bar_fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                    font=dict(color="#c9c1b5", family="DM Sans"), margin=dict(l=8,r=30,t=10,b=8), height=330,
                    xaxis_title="Unidades", yaxis_title=None, showlegend=False,
                    xaxis=dict(gridcolor="rgba(200,173,131,.10)"), yaxis=dict(showgrid=False))
                st.plotly_chart(bar_fig, use_container_width=True, config={"displayModeBar": False})
            else:
                st.info("El ranking aparecerá cuando existan ventas en este periodo.")

        with right_stats:
            st.subheader("Ventas por método de pago")
            if not sales.empty:
                payment_df = sales.copy()
                payment_df["payment_method"] = payment_df["payment_method"].fillna("Sin especificar").replace("", "Sin especificar")
                payment_df = payment_df.groupby("payment_method", as_index=False)["total"].sum()
                payment_fig = px.pie(payment_df, names="payment_method", values="total", hole=.66)
                payment_fig.update_traces(textposition="inside", textinfo="percent+label", marker=dict(line=dict(color="#101010", width=2)))
                payment_fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#e9e2d7", family="DM Sans"),
                    margin=dict(l=8,r=8,t=10,b=8), height=330, showlegend=False)
                st.plotly_chart(payment_fig, use_container_width=True, config={"displayModeBar": False})
            else:
                st.info("El gráfico aparecerá cuando existan ventas en este periodo.")

        st.divider()
        st.subheader("Desglose mensual")
        if not monthly_df.empty:
            monthly_display = monthly_df.copy()
            for col in ["Ingresos", "Costo de productos", "Gastos", "Utilidad"]:
                monthly_display[col] = monthly_display[col].map(cop)
            st.dataframe(monthly_display, hide_index=True, use_container_width=True)

        bottom_left, bottom_right = st.columns(2, gap="large")
        with bottom_left:
            st.subheader("Detalle de productos")
            if not items_df.empty:
                detail_products = items_df.groupby("product_name", as_index=False).agg(
                    Unidades=("quantity", "sum"), Ingresos=("line_total", "sum")
                ).sort_values("Ingresos", ascending=False)
                detail_products["Ingresos"] = detail_products["Ingresos"].map(cop)
                detail_products = detail_products.rename(columns={"product_name": "Producto"})
                st.dataframe(detail_products, hide_index=True, use_container_width=True)
            else:
                st.caption("No hay productos vendidos en las fechas elegidas.")
        with bottom_right:
            st.subheader("Resumen de gastos")
            if not expenses.empty:
                expense_summary = expenses.groupby("category", as_index=False)["amount"].sum().sort_values("amount", ascending=False)
                expense_summary["amount"] = expense_summary["amount"].map(cop)
                expense_summary = expense_summary.rename(columns={"category": "Categoría", "amount": "Total"})
                st.dataframe(expense_summary, hide_index=True, use_container_width=True)
            else:
                st.caption("No hay gastos registrados en las fechas elegidas.")

        st.caption("La utilidad estimada se calcula como ingresos menos costo de productos vendidos y gastos registrados. Es una estimación y no incluye impuestos ni costos no registrados.")
