"""Small reusable HTML building blocks for the glass UI."""

from html import escape

import streamlit as st

# Minimal line icons (24x24, stroke-based).
_ICON_PATHS = {
    "activity": '<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>',
    "droplet": '<path d="M12 2.7s-6 6.6-6 11.3a6 6 0 0 0 12 0c0-4.7-6-11.3-6-11.3z"/>',
    "alert": '<path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9v4"/><path d="M12 17h.01"/>',
    "check": '<circle cx="12" cy="12" r="10"/><path d="m8 12 3 3 5-6"/>',
    "list": '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "body": '<circle cx="12" cy="5" r="2"/><path d="M12 7v7m0 0-3 7m3-7 3 7M6 10h12"/>',
    "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
    "chart": '<path d="M3 3v18h18"/><path d="M7 16v-5M12 16V8M17 16v-8"/>',
    "heart": '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 21.2l8.8-8.8a5.5 5.5 0 0 0 0-7.8z"/>',
    "database": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14c0 1.7 4 3 9 3s9-1.3 9-3V5"/><path d="M3 12c0 1.7 4 3 9 3s9-1.3 9-3"/>',
    "cpu": '<rect x="5" y="5" width="14" height="14" rx="2"/><path d="M9 9h6v6H9zM9 1v4M15 1v4M9 19v4M15 19v4M1 9h4M1 15h4M19 9h4M19 15h4"/>',
}


def icon(name: str, size: int = 20, stroke: float = 2) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" '
            f'fill="none" stroke="currentColor" stroke-width="{stroke}" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{_ICON_PATHS[name]}</svg>')


def html(markup: str) -> None:
    st.markdown(markup, unsafe_allow_html=True)


def page_header(eyebrow: str, title: str, subtitle: str = "") -> None:
    sub = f'<p class="page-sub">{escape(subtitle)}</p>' if subtitle else ""
    html(f'<div style="margin-bottom:1.6rem"><p class="eyebrow">{escape(eyebrow)}</p>'
         f'<h1 class="page-title">{escape(title)}</h1>{sub}</div>')


def card_title(text: str, icon_name: str) -> str:
    return f'<div class="card-title"><span class="ico">{icon(icon_name, 18)}</span>{escape(text)}</div>'


def stat_card(label: str, value, icon_name: str, hint: str = "", tone: str = "") -> None:
    hint_html = f'<p class="hint">{escape(hint)}</p>' if hint else ""
    html(f'<div class="glass lift stat"><div class="ico {tone}">{icon(icon_name, 22)}</div>'
         f'<div><p class="label">{escape(label)}</p><p class="value">{escape(str(value))}</p>{hint_html}</div></div>')


def empty_state(title: str, text: str, icon_name: str = "activity") -> None:
    html(f'<div class="empty"><div class="ico">{icon(icon_name, 26)}</div>'
         f'<h4>{escape(title)}</h4><p>{escape(text)}</p></div>')


def result_pill(result: int) -> str:
    return ('<span class="pill pos">Diabetic</span>' if result == 1
            else '<span class="pill neg">Non-Diabetic</span>')


def disclaimer(text: str) -> None:
    html(f'<div class="disclaimer">{icon("info", 18)}<div>{escape(text)}</div></div>')


def glass(key: str):
    """A Streamlit container styled as a glass card. `key` must be unique."""
    return st.container(key=f"glass_{key}")
