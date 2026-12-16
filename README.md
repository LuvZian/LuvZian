# 김선아 · LuvZian

Java와 Spring Boot를 중심으로 웹 서비스를 개발합니다.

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

<a name="pawmento"></a>

### PawMento · 포멘토

반려동물과 보낸 하루를 사진과 음성으로 기록하고, 달력과 지도에서 다시 보는 서비스입니다.

**팀 리더** · 5인 팀 · 2026.11–12

[서비스](https://pawmento.newlecture.com) · [저장소](https://github.com/likelion-backendschool-9th/pawmento) · [내 PR](https://github.com/likelion-backendschool-9th/pawmento/pulls?q=is%3Apr+author%3ALuvZian)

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

#### 주요 기여

- **일기·오늘의 질문** · 사진과 음성 첨부를 화면과 API에 연결하고, 달력과 질문 회차별 조회를 구현했습니다.
- **추억 지도** · 사진 GPS를 일기에 연결하고, 공유에 동의한 기록의 위치를 권한이 있는 가족에게 표시했습니다.
- **일상 홈·기억의 정원** · 홈에 최근 일기를 요약하고, 정원에서 지난 기록을 무작위로 불러오는 화면과 API를 구현했습니다.

#### 구현 사례 · 위치정보 동의 철회

일기 위치를 저장하기 직전에 동의 상태를 다시 확인합니다. 동의를 철회하면 일기와 사진은 보존하고 좌표·장소명·지도 핀을 삭제하도록 구현했습니다.

[저장 검증 PR](https://github.com/likelion-backendschool-9th/pawmento/pull/1122) · [철회 처리 PR](https://github.com/likelion-backendschool-9th/pawmento/pull/1135)

<a name="devmozip"></a>

### DevMozip · 데브모집

개발자가 사이드 프로젝트 팀원을 모집하고, 협업 이력과 리뷰를 남기는 서비스입니다.

**프로젝트 개발** · 4인 팀

[서비스](https://devmozip.newlecture.com) · [저장소](https://github.com/likelion-backendschool-9th/DevMozip) · [내 PR](https://github.com/likelion-backendschool-9th/DevMozip/pulls?q=is%3Apr+author%3ALuvZian)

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

#### 주요 기여

- **모집·지원** · 공고 작성, 지원자 승인·거절, 팀원 관리 화면을 API에 연결했습니다.
- **활동·협업 리뷰** · 참여 이력을 프로필과 연결하고, 프로젝트 종료 후 작성한 리뷰를 신뢰 온도에 반영했습니다.
- **메인 화면·공통 UI** · 프론트엔드 초기 구조와 공통 UI를 설계하고, 북마크·좋아요를 저장 목록에 연결했습니다.

#### 구현 사례 · 제출 포트폴리오 보존

원본이 바뀌어도 지원 당시 내용을 열람할 수 있도록 제출본을 JSONB 스냅샷으로 저장했습니다. 지원서와 제출본은 한 트랜잭션에서 저장하며, 실패하면 함께 롤백됩니다.

[구현 커밋](https://github.com/likelion-backendschool-9th/DevMozip/commit/ccd690d6) · [설계 문서](https://github.com/likelion-backendschool-9th/DevMozip/blob/develop/docs/project-portfolio-snapshots.md)

<a name="tech-stack"></a>

## `>` 기술 스택

| 백엔드 | 프론트엔드 | 데이터베이스 | 개발 도구 |
| --- | --- | --- | --- |
| Java 21 · Spring Boot 4 · Spring Data JPA | TypeScript · React · Next.js | PostgreSQL | Git · GitHub · Docker · Figma |
