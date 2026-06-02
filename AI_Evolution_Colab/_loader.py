"""
AI Evolution Colab 리소스 로더 유틸리티
Google Drive에 저장된 HTML 템플릿, CSS, JSON 데이터를 로딩합니다.
"""
import json
import os

# 현재 _loader.py 파일이 위치한 디렉토리를 기준으로 BASE_PATH를 자동 설정합니다.
BASE_PATH = os.path.dirname(os.path.abspath(__file__))

def set_base_path(path):
    """리소스 기본 경로를 변경합니다."""
    global BASE_PATH
    BASE_PATH = path


def _resolve(section, filename):
    """섹션 번호와 파일명으로 전체 경로를 조립합니다."""
    if isinstance(section, int) or (isinstance(section, str) and section.isdigit()):
        section_dir = f"section{int(section):02d}"
    else:
        section_dir = str(section)
    return os.path.join(BASE_PATH, section_dir, filename)


def load_html(section, filename='template.html'):
    """HTML 템플릿 파일을 문자열로 로딩합니다."""
    path = _resolve(section, filename)
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()


def load_css(section, filename='styles.css'):
    """CSS 파일을 로딩하고 <style> 태그로 감싸 반환합니다."""
    path = _resolve(section, filename)
    with open(path, 'r', encoding='utf-8') as f:
        css = f.read()
    return f"<style>\n{css}\n</style>"


def load_json(section, filename='data.json'):
    """JSON 데이터 파일을 파싱하여 반환합니다."""
    path = _resolve(section, filename)
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def inject_css(section, filename='styles.css'):
    """CSS를 로딩하고 IPython HTML로 바로 주입합니다."""
    from IPython.display import display, HTML
    display(HTML(load_css(section, filename)))
