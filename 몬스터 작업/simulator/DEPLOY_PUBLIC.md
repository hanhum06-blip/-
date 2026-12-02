# 통합 레이드 3D 시뮬레이터 공개 배포 가이드

`public_web/index.html`은 **외부 CDN이나 백엔드 없이 단일 HTML 파일로 완전 동작**하도록 제작되었습니다. 아래 방법 중 하나를 선택하면 누구나 링크로 접속할 수 있습니다.

## 방법 1. 무설치 10초 공개 배포 (Netlify Drop / Cloudflare Pages)
1. [Netlify Drop](https://app.netlify.com/drop) 또는 Cloudflare Pages에 접속합니다.
2. 이 프로젝트의 `public_web` 폴더를 브라우저 화면에 **드래그 앤 드롭**합니다.
3. 생성된 `https://xxxx.netlify.app` (또는 `pages.dev`) 링크를 팀원/유저들에게 공유하면 누구나 PC·모바일에서 바로 체험할 수 있습니다.

## 방법 2. GitHub Pages 무료 호스팅
1. GitHub 저장소에 `public_web/index.html`을 `index.html`로 업로드합니다.
2. `Settings → Pages → Deploy from a branch`를 활성화하면 `https://<아이디>.github.io/<저장소>/` 주소로 공개됩니다.

## 방법 3. 내 PC / 사내·같은 Wi-Fi에서 바로 열기
```bash
python3 simulator/server.py
```
실행 후 출력되는 `http://localhost:8080` 또는 `http://<내부IP>:8080` 주소로 접속합니다.
