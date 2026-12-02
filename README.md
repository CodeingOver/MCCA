# MCCA

Trợ lý tự động hóa cho tựa game **CrossCore / 交錯戰線 (交错战线)** dựa trên kiến trúc nhận diện hình ảnh & điều khiển mô phỏng, giúp làm nhiệm vụ hằng ngày hoàn toàn tự động!  
Được phát triển trên nền tảng **[MaaFramework](https://github.com/MaaXYZ/MaaFramework)** (fork & mở rộng hỗ trợ **Đài Loan / Phồn thể** và **Android Shizuku** từ [MaaXYZ/MCCA](https://github.com/MaaXYZ/MCCA)).

## Tính năng hiện có

1. **Khởi động game** (`启动游戏`)
2. **Nhận gói quà miễn phí hằng ngày** (`每日免费礼包`)
3. **Mua vật phẩm trong Cửa hàng giới hạn** (`限时贸易所购买`)
4. **Thám hiểm hằng ngày** (`每日探索` — mặc định dùng thể lực hồi tự nhiên hoặc chọn số lần thủ công)
5. **Diễn tập mô phỏng / Đấu trường** (`模拟军演` — lọc ngưỡng lực chiến đối thủ và đánh đến hết lượt)
6. **Cơ sở hạ tầng / Căn cứ** (`基建` — thu tài nguyên, đổi ca nhân viên, trao đổi đơn hàng bạn bè)
7. **Phó bản tuần** (`周本` — hỗ trợ ải 1 (45 Vi Tinh) và ải 5 (120 Vi Tinh), cần xếp sẵn 1 đội)
8. **Nhận thưởng** (`领取奖励` — hộp thư + nhiệm vụ ngày + Battle Pass)
9. **Thí luyện lịch chiến** (`历战试炼` — đang thử nghiệm, hỗ trợ đánh Boss giới hạn)
10. **Đóng game** (`关闭游戏`)

## Server hỗ trợ

| Server | Ngôn ngữ game | Package ID | Ghi chú |
| --- | --- | --- | --- |
| **Đài Loan (台服)** | Tiếng Trung Phồn thể (`zh_tw`) | `com.gamebeans.gp.jczx` | Dùng chung model OCR đa ngôn ngữ `PP-OCRv6 (small)` & pipeline Phồn thể |
| **Trung Quốc (官服)** | Tiếng Trung Giản thể (`zh_cn`) | `com.megagame.crosscore` | Model OCR đa ngôn ngữ `PP-OCRv6 (small)` |
| **Bilibili (B 服)** | Tiếng Trung Giản thể (`zh_cn`) | `com.megagame.crosscore.bilibili` | Dùng chung model OCR `PP-OCRv6 (small)` |

## Hướng dẫn sử dụng

### Android (Shizuku / Root — chạy trực tiếp trên điện thoại, không cần PC)

Project hỗ trợ đóng gói thành APK gốc thông qua **[MaaFwApp](https://github.com/Aliothmoon/MaaFwApp)**, sử dụng **Shizuku** (không cần Root) hoặc **Root**:

- **Yêu cầu hệ thống:** Android 9.0 (API 28) trở lên.
- **Tải APK trực tiếp:** Vào mục **[Releases](https://github.com/CodeingOver/MCCA/releases)** để tải thẳng file `.apk` (không cần giải nén):
  - Điện thoại Android thật: **`MCCA-android-arm64-v8a-*.apk`**
  - Giả lập Android x86 trên PC: **`MCCA-android-x86_64-*.apk`**
  - *(File `.sha256` chỉ dùng để đối chiếu kiểm tra toàn vẹn file, không cần cài trên điện thoại.)*
- **Các bước cài đặt lần đầu:**
  1. Cài và khởi động **Shizuku** (Android 11+ có thể bật trực tiếp trên máy bằng *Gỡ lỗi không dây / Wireless Debugging*, không cần máy tính).
  2. Tải và cài file `.apk`, cấp quyền **Thông báo** và **Bỏ tối ưu pin (Battery whitelist)**.
  3. Mở ứng dụng **MCCA**, chọn chế độ quyền **Shizuku** (hoặc **Root**) và cấp quyền.
  4. Chọn server (**台服 (繁體中文)** / **官服** / **B 服**), tích các nhiệm vụ muốn chạy rồi bấm bắt đầu.
- **Lưu ý cho điện thoại màn hình dài (19.5:9 / 20:9):** Toàn bộ tọa độ và ảnh mẫu của MCCA được thiết kế cho tỷ lệ **16:9 (`1280×720`)**. Nếu chạy chế độ hiển thị trực tiếp (Foreground) bị lệch vị trí bấm, hãy chuyển sang **chế độ chạy nền Virtual Display 720P (`1280×720`)** tích hợp sẵn trong ứng dụng.

### Windows / macOS / Linux (chạy với giả lập PC qua ADB)

Tải bản build Desktop tại tab **Actions** (workflow `install.yml`) hoặc [Releases](https://github.com/CodeingOver/MCCA/releases):

- **Windows:** Tải `MCCA-win-x86_64`, giải nén và chạy GUI **MFAAvalonia** (cần cài đặt .NET runtime nếu máy chưa có).
- **macOS:** Tải `MCCA-macos-aarch64` (Apple Silicon M1/M2/M3...) hoặc `MCCA-macos-x86_64` (Intel).
- **Linux:** Tải `MCCA-linux-x86_64` hoặc `MCCA-linux-aarch64`.

**Lưu ý khi dùng giả lập trên PC:**
1. Đặt độ phân giải giả lập theo tỷ lệ **16:9**, khuyến nghị **`1280×720` (720p)**.
2. Nếu dùng MuMu Player, hãy tắt tùy chọn *"Giữ hoạt động khi chạy nền"* trong cài đặt giả lập.
3. Không đặt thư mục giả lập hoặc MCCA trong đường dẫn chứa ký tự đặc biệt.
4. Khi báo lỗi / bị kẹt, vui lòng gửi kèm file log `debug/maa.log` và ảnh chụp màn hình game tại thời điểm lỗi.

## Tự build từ mã nguồn

*Chỉ dành cho lập trình viên muốn tự biên dịch hoặc chỉnh sửa pipeline; người dùng phổ thông chỉ cần tải sẵn bản build ở mục **Actions / Releases**.*

1. Clone đầy đủ repository cùng submodule `MaaCommonAssets`:

   ```bash
   git clone --recursive https://github.com/CodeingOver/MCCA.git
   cd MCCA
   ```

2. Tải gói [MaaFramework v5.16.1](https://github.com/MaaXYZ/MaaFramework/releases/tag/v5.16.1) đúng hệ điều hành và giải nén vào thư mục `deps/`.

3. Đóng gói tài nguyên & model OCR (`PP-OCRv6` đa ngôn ngữ):

   ```bash
   python3 ./tools/install.py
   ```

   *(Hoặc dùng `python3 ./tools/install.py --resource-only` nếu chỉ đóng gói phần tài nguyên cho Android APK.)*

4. Kiểm tra tính hợp lệ của pipeline:

   ```bash
   python3 -m pip install "maafw==5.16.1"
   python3 ./tools/ci/check_resource.py ./assets/resource/base/ ./assets/resource/bilibili/
   python3 ./tools/ci/check_resource.py ./assets/resource/base/ ./assets/resource/tw/
   ```

Kết quả build sẽ nằm trong thư mục `install/`.

## Tài liệu phát triển

- [MaaFramework Quick Start](https://github.com/MaaXYZ/MaaFramework/blob/main/docs/zh_cn/1.1-%E5%BF%AB%E9%80%9F%E5%BC%80%E5%A7%8B.md)
- [MaaFwApp Android Integration](https://github.com/Aliothmoon/MaaFwApp/blob/main/INTEGRATION.md)
- [MFAAvalonia GUI](https://github.com/MaaXYZ/MFAAvalonia)

## Cộng đồng (Upstream CN)

- Nhóm QQ MCCA: `950540737`
- Nhóm QQ phát triển MaaFramework: `595990173`

## Ghi công

- **[MaaFramework](https://github.com/MaaXYZ/MaaFramework)** — Nền tảng tự động hóa nhận diện hình ảnh
- **[MaaXYZ/MCCA](https://github.com/MaaXYZ/MCCA)** — Dự án MCCA gốc
- **[Aliothmoon/MaaFwApp](https://github.com/Aliothmoon/MaaFwApp)** — Vỏ ứng dụng Android hỗ trợ Shizuku / Root
- **[MFAAvalonia](https://github.com/MaaXYZ/MFAAvalonia)** — Giao diện đồ họa đa nền tảng cho Desktop
