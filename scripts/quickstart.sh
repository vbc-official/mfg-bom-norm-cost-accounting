#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="276"
SKILL_SLUG="mfg-bom-norm-cost-accounting"
REPO_URL="https://github.com/vbc-official/mfg-bom-norm-cost-accounting.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Bản vẽ kỹ thuật và công thức sản phẩm" "Danh mục chi tiết linh kiện, nguyên liệu chính, phụ liệu, bao bì và bán thành phẩm cấu thành 1 đơn vị thành phẩm."
  printf '  - %s: %s\n' "Tỷ lệ hao hụt định mức" "Tỷ lệ phế liệu cắt gọt, bay hơi, thử máy hoặc hao hụt công đoạn được bộ phận Kỹ thuật và Sản xuất phê duyệt."
  printf '  - %s: %s\n' "Dữ liệu đơn giá vật tư và nhân công" "Giá nhập kho bình quân gia quyền hoặc FIFO của NVL, đơn giá nhân công trực tiếp theo giờ công hoặc sản phẩm."
  printf '  - %s: %s\n' "Chi phí sản xuất chung (Overhead)" "Khấu hao máy móc, điện nước xưởng, lương quản lý phân xưởng, bảo trì và tiêu thức phân bổ (giờ máy, giờ công, sản lượng)."
  printf '  - %s: %s\n' "Số liệu sản lượng và dở dang (WIP)" "Sản lượng nhập kho thành phẩm trong kỳ và mức độ hoàn thành của bán thành phẩm dở dang cuối kỳ."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng cấu trúc Multi-level BOM chuẩn có mã vật tư, đơn vị tính, định mức Net, tỷ lệ hao hụt và định mức Gross."
  printf '%s\n' "2. [ ] Bảng tính Giá thành tiêu chuẩn (Standard Cost Sheet) và Giá thành thực tế theo từng mã sản phẩm/lệnh sản xuất."
  printf '%s\n' "3. [ ] Báo cáo phân tích chênh lệch chi phí NVL, nhân công và sản xuất chung (Standard vs Actual Variance)."
  printf '%s\n' "4. [ ] Quy trình kiểm soát thay đổi kỹ thuật (ECN) và phê duyệt phiên bản BOM trước khi chạy lệnh sản xuất."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
