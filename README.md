# 김선아 · LuvZian

Java와 Spring Boot를 중심으로 화면, API, 데이터를 연결하는 웹 서비스를 만듭니다.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/profile-terminal-static.png" />
  <img src="assets/profile-terminal.gif" width="864" alt="LuvZian의 터미널에서 ls ./projects를 실행하면 pawmento/와 devmozip/가 표시됩니다." />
</picture>

<a name="projects"></a>

## `>` 프로젝트

<p>
  <a href="#pawmento"><img src="assets/pawmento-cover.webp" width="48%" alt="포멘토 상세로 이동. 달력, 추억 지도, 기억의 정원 화면 미리보기." /></a>
  <a href="#devmozip"><img src="assets/devmozip-cover.webp" width="48%" alt="데브모집 상세로 이동. 개발자 프로젝트 모집 목록 미리보기." /></a>
</p>

- [**포멘토**](#pawmento) · 5인 팀 리더로서 일기·질문, 사진 위치정보 동의와 가족 공유를 구현했습니다.
- [**데브모집**](#devmozip) · 프로젝트 모집·지원, 제출 포트폴리오 보존, 협업 리뷰를 구현했습니다.

[기술 스택 ↓](#tech-stack)

---

<a name="pawmento"></a>

## `>` PawMento · 포멘토

**반려동물과 보낸 하루를 사진과 목소리로 기록하고, 달력과 지도에서 다시 만나는 모바일 웹 서비스**

**팀 리더** · 5인 팀 · 2026.11–12<br />
**담당** · 일기·오늘의 질문, 사진 위치·가족 공유, 일상 홈·기억의 정원

[개발 서버](https://pawmento.newlecture.com) · [프로젝트 저장소](https://github.com/likelion-backendschool-9th/pawmento) · [내 PR](https://github.com/likelion-backendschool-9th/pawmento/pulls?q=is%3Apr+author%3ALuvZian)

<table>
  <thead>
    <tr><th>일기와 달력</th><th>추억 지도</th><th>기억의 정원</th></tr>
  </thead>
  <tbody>
    <tr>
      <td align="center"><a href="https://github.com/likelion-backendschool-9th/pawmento#오늘의-질문에-답하고-달력에서-다시-만나기"><img src="assets/pawmento-calendar.webp" width="190" alt="달력에서 날짜를 골라 반려동물 일기를 다시 보는 포멘토 화면" /></a></td>
      <td align="center"><a href="https://github.com/likelion-backendschool-9th/pawmento#추억-지도와-산책-기록"><img src="assets/pawmento-memory-map.webp" width="190" alt="일기에 남긴 장소를 기억핀으로 보여주는 포멘토 추억 지도" /></a></td>
      <td align="center"><a href="https://github.com/likelion-backendschool-9th/pawmento#기억의-정원에서-한-장의-엽서로"><img src="assets/pawmento-garden.webp" width="190" alt="기억의 정원에서 나비를 눌러 지난 일기의 사진과 내용을 다시 보는 화면" /></a></td>
    </tr>
  </tbody>
</table>

### 맡은 구현

- **일기와 오늘의 질문** · 일기와 질문 답변에 사진·음성을 첨부할 수 있도록 작성·수정 화면과 API를 연결했습니다. 일기는 달력에서, 지난 답변은 질문 회차별로 다시 볼 수 있게 했습니다. [일기 문서](https://github.com/likelion-backendschool-9th/pawmento/blob/develop/docs/diary/README.md) · [질문 답변 PR](https://github.com/likelion-backendschool-9th/pawmento/pull/541) · [첨부 PR](https://github.com/likelion-backendschool-9th/pawmento/pull/552)
- **사진 위치와 가족 공유** · 동의한 사용자의 사진 GPS를 일기 위치에 연결하고 추억 지도에 핀으로 표시했습니다. 공유에 동의한 기록의 위치만 조회 권한이 있는 가족에게 표시했습니다. [가족 위치 조회 PR](https://github.com/likelion-backendschool-9th/pawmento/pull/1118)
- **일상 홈과 기억의 정원** · 홈에 최근 일기를 요약해 보여주고, 정원에서 나비를 누르면 저장해 둔 기록 한 편을 무작위로 다시 볼 수 있도록 조회 API와 화면을 구현했습니다. [정원 API PR](https://github.com/likelion-backendschool-9th/pawmento/pull/726) · [화면 연결 PR](https://github.com/likelion-backendschool-9th/pawmento/pull/740)

### 기술 결정 · 위치 저장과 동의 철회

일기를 작성하는 도중 위치정보 동의를 철회하면, 작성 시작 시점의 권한으로 위치가 다시 저장될 수 있습니다. 저장 직전에 현재 동의 상태를 재확인하고, 철회 요청을 처리할 때 일기와 사진은 보존하면서 좌표·장소명·지도 핀을 삭제하도록 연결했습니다. [저장 검증 PR](https://github.com/likelion-backendschool-9th/pawmento/pull/1122) · [철회 처리 PR](https://github.com/likelion-backendschool-9th/pawmento/pull/1135)

`Java 21` · `Spring Boot 4` · `PostgreSQL` · `Next.js` · `TypeScript` · `PWA`

---

<a name="devmozip"></a>

## `>` DevMozip · 데브모집

**사이드 프로젝트의 팀원 모집부터 지원·팀 구성, 협업 리뷰까지 이어지는 개발자 협업 플랫폼**

**4인 팀 프로젝트**<br />
**담당** · 프로젝트 모집·관리, 활동·협업 리뷰·신뢰 온도, 북마크, 메인 화면·프론트엔드 구조

[배포 서비스](https://devmozip.newlecture.com) · [프로젝트 저장소](https://github.com/likelion-backendschool-9th/DevMozip) · [내 PR](https://github.com/likelion-backendschool-9th/DevMozip/pulls?q=is%3Apr+author%3ALuvZian)

<table>
  <thead>
    <tr><th>프로젝트 탐색</th><th>프로젝트 상세와 팀원</th></tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="https://devmozip.newlecture.com/projects"><img src="assets/devmozip-projects.png" width="380" alt="기술 스택과 모집 상태로 검색하는 데브모집 프로젝트 목록" /></a></td>
      <td><a href="https://github.com/likelion-backendschool-9th/DevMozip#서비스-화면"><img src="assets/devmozip-project-detail.webp" width="380" alt="프로젝트 소개와 기술 스택, 모집 직군, 참여 팀원을 보여주는 데브모집 상세 화면" /></a></td>
    </tr>
  </tbody>
</table>

### 맡은 구현

- **모집과 지원자 관리** · 모집 공고 생성·수정부터 지원서 접수, 승인·거절, 팀원 관리까지 이어지는 흐름을 구현하고 화면을 실제 API에 연결했습니다. [지원 흐름 문서](https://github.com/likelion-backendschool-9th/DevMozip/blob/develop/docs/project-applications.md)
- **협업 활동과 리뷰** · 참여 프로젝트가 프로필 활동에 남도록 연결했습니다. 프로젝트가 종료되면 팀원이 협업 리뷰를 작성할 수 있게 하고 그 결과를 프로필의 신뢰 온도에 반영했습니다. [활동 연동 PR](https://github.com/likelion-backendschool-9th/DevMozip/pull/124) · [리뷰 문서](https://github.com/likelion-backendschool-9th/DevMozip/blob/develop/docs/project-reviews.md)
- **메인 화면과 공통 UI** · 메인 페이지와 프론트엔드 초기 구조, 공통 UI를 설계했습니다. 프로젝트 북마크와 좋아요를 저장 목록과 연결했습니다. [팀원별 담당 영역](https://github.com/likelion-backendschool-9th/DevMozip#팀원-소개) · [북마크 문서](https://github.com/likelion-backendschool-9th/DevMozip/blob/develop/docs/project-bookmarks.md)

### 기술 결정 · 지원 당시 포트폴리오 보존

지원자가 원본 포트폴리오를 수정하거나 삭제해도 주최자가 지원 당시 내용을 확인할 수 있도록, 제출 시점의 내용을 JSONB 스냅샷으로 저장했습니다. 지원서와 스냅샷을 한 트랜잭션으로 저장해 제출본 저장에 실패하면 지원서도 롤백되도록 했습니다. [구현 커밋](https://github.com/likelion-backendschool-9th/DevMozip/commit/ccd690d6) · [스냅샷 설계](https://github.com/likelion-backendschool-9th/DevMozip/blob/develop/docs/project-portfolio-snapshots.md)

`Java 21` · `Spring Boot` · `PostgreSQL` · `Next.js` · `TypeScript` · `CSS Modules`

---

<a name="tech-stack"></a>

## `>` 기술 스택

| 백엔드 | 프론트엔드 | 데이터베이스 | 협업·개발 도구 |
| --- | --- | --- | --- |
| Java · Spring Boot · Spring Data JPA | TypeScript · React · Next.js | PostgreSQL | Git · GitHub · Docker · Figma |

[`cd ./projects` 프로젝트 목록으로 ↑](#projects)
