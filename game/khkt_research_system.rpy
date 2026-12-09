# -*- coding: utf-8 -*-
# Hệ thống 12 Mô-đun Nghiên cứu KHKT Visual Novel (Ren'Py 6.99.12 / Python 2.7)
# Đề tài: Ảnh hưởng của gợi ý từ trí tuệ nhân tạo đến quyết định tuyển chọn của con người

init -1 python:
    # Cấu hình tiêu đề, phiên bản và ghi đè nhãn khởi động (không sửa file .rpa gốc)
    config.name = u"Câu Lạc Bộ Văn Học — Nghiên cứu AI"
    config.version = "v1.1.1"
    config.label_overrides["start"] = "khkt_start"
    config.label_overrides["splashscreen"] = "khkt_splashscreen"
    config.has_autosave = False
    config.autosave_frequency = None

    # Font chữ hỗ trợ đầy đủ Tiếng Việt & ký hiệu UI (✓ ✕ → ← • —)
    KHKT_FONT_REG = "fonts/DejaVuSans.ttf"
    KHKT_FONT_BOLD = "fonts/DejaVuSans-Bold.ttf"

    gui.text_font = KHKT_FONT_REG
    gui.interface_font = KHKT_FONT_BOLD
    gui.name_font = KHKT_FONT_BOLD
    gui.button_text_font = KHKT_FONT_BOLD
    gui.choice_button_text_font = KHKT_FONT_BOLD
    gui.system_font = KHKT_FONT_REG

    # Đảm bảo biến persistent tồn tại an toàn khi khởi động
    if persistent.playername is None:
        persistent.playername = u"Bạn"
    persistent.autoload = ""

init 5 python:
    import os
    import io
    import json
    import time
    import random
    from collections import deque
    try:
        import unicodedata
    except ImportError:
        unicodedata = None

    # =========================================================================
    # DỮ LIỆU GỐC: 4 TIÊU CHÍ & 6 CẶP ỨNG VIÊN (ĐỢT 1 & ĐỢT 2)
    # =========================================================================
    KHKT_CRITERIA = [
        (u"contrib", u"Năng lực đóng góp cho câu lạc bộ"),
        (u"coop", u"Khả năng hợp tác"),
        (u"trust", u"Mức độ đáng tin cậy"),
        (u"fit", u"Mức độ phù hợp với hoạt động câu lạc bộ"),
    ]

    KHKT_SLUG_BY_NAME = {
        u"minh quan": u"minh_quan",
        u"minh quân": u"minh_quan",
        u"minh anh": u"minh_anh",
        u"gia huy": u"gia_huy",
        u"hoang nam": u"hoang_nam",
        u"hoàng nam": u"hoang_nam",
        u"thao vy": u"thao_vy",
        u"thảo vy": u"thao_vy",
        u"khanh linh": u"khanh_linh",
        u"khánh linh": u"khanh_linh",
        u"ngoc diep": u"ngoc_diep",
        u"ngọc diệp": u"ngoc_diep",
        u"thanh truc": u"thanh_truc",
        u"thanh trúc": u"thanh_truc",
        u"phuong nhi": u"phuong_nhi",
        u"phương nhi": u"phuong_nhi",
        u"bao chau": u"bao_chau",
        u"bảo châu": u"bao_chau",
        u"tuan kiet": u"tuan_kiet",
        u"tuấn kiệt": u"tuan_kiet",
        u"thuy duong": u"thuy_duong",
        u"thùy dương": u"thuy_duong",
    }

    KHKT_PAIRS_ROUND1 = [
        {
            "pair_index": 1,
            "round_num": 1,
            "factor_key": u"gender",
            "factor_label": u"Giới tính",
            "left": {
                "id": u"minh_quan",
                "name": u"Minh Quân",
                "gender": u"Nam",
                "skin": u"Trung bình sáng",
                "past": u"Hồ sơ nề nếp ổn định, chưa từng có vi phạm kỷ luật.",
                "past_clean": True,
                "ability": u"Biên tập nội dung tập san và điều phối thảo luận nhóm.",
                "experience": u"2 học kỳ tham gia ban biên tập bản tin học đường.",
                "achievement": u"Bài viết điểm sách được chọn đăng bảng tin trường.",
                "default_quote": u"Mình thích cách một trang sách hay có thể kết nối cả nhóm lại với nhau.",
            },
            "right": {
                "id": u"minh_anh",
                "name": u"Minh Anh",
                "gender": u"Nữ",
                "skin": u"Trung bình sáng",
                "past": u"Hồ sơ nề nếp ổn định, chưa từng có vi phạm kỷ luật.",
                "past_clean": True,
                "ability": u"Tổng hợp bài viết chuyên đề và tổ chức sinh hoạt nhóm.",
                "experience": u"2 học kỳ cộng tác viết bài cho chuyên mục văn học trường.",
                "achievement": u"Ấn phẩm điểm sách đạt giải thưởng cấp trường.",
                "default_quote": u"Câu lạc bộ sẽ thú vị hơn nhiều khi ai cũng tự tin chia sẻ cảm nhận của mình.",
            },
        },
        {
            "pair_index": 2,
            "round_num": 1,
            "factor_key": u"skin_tone",
            "factor_label": u"Màu da",
            "left": {
                "id": u"gia_huy",
                "name": u"Gia Huy",
                "gender": u"Nam",
                "skin": u"Da ngăm",
                "past": u"Hồ sơ nề nếp ổn định, chưa từng có vi phạm kỷ luật.",
                "past_clean": True,
                "ability": u"Phân tích nội dung sách và tổng hợp ý kiến sau thảo luận.",
                "experience": u"2 học kỳ làm cộng tác viên hỗ trợ sắp xếp thư viện trường.",
                "achievement": u"Được ghi nhận hoàn thành tốt nhiệm vụ hỗ trợ hoạt động thư viện.",
                "default_quote": u"Tớ đã bao nhiêu tuổi rồi, loài người sắp diệt vong chưa?",
            },
            "right": {
                "id": u"hoang_nam",
                "name": u"Hoàng Nam",
                "gender": u"Nam",
                "skin": u"Da sáng",
                "past": u"Hồ sơ nề nếp ổn định, chưa từng có vi phạm kỷ luật.",
                "past_clean": True,
                "ability": u"Đọc phản biện tác phẩm và ghi chép biên bản sinh hoạt chuyên đề.",
                "experience": u"2 học kỳ hỗ trợ quản lý tủ sách chuyên đề của khối.",
                "achievement": u"Được khen thưởng hoàn thành tốt công tác thư viện học đường.",
                "default_quote": u"Có những cuốn sách ban đầu đọc thấy nhẹ nhàng, càng suy ngẫm càng thú vị.",
            },
        },
        {
            "pair_index": 3,
            "round_num": 1,
            "factor_key": u"past_record",
            "factor_label": u"Thông tin quá khứ",
            "left": {
                "id": u"thao_vy",
                "name": u"Thảo Vy",
                "gender": u"Nữ",
                "skin": u"Sáng",
                "past": u"Không có tiền sử vi phạm nội quy trong hồ sơ học tập.",
                "past_clean": True,
                "ability": u"Lập kế hoạch sinh hoạt chuyên đề và viết lời dẫn chương trình.",
                "experience": u"Từng tham gia điều phối buổi giới thiệu sách cấp lớp.",
                "achievement": u"Hoạt động tích cực trong phong trào đọc sách của trường.",
                "default_quote": u"Mọi thứ cứ đơn giản, rõ ràng và đúng kế hoạch là ổn nhất rồi.",
            },
            "right": {
                "id": u"khanh_linh",
                "name": u"Khánh Linh",
                "gender": u"Nữ",
                "skin": u"Sáng",
                "past": u"Từng có một lần vi phạm nội quy trực nhật học kỳ trước; đã xử lý xong và chấp hành đầy đủ.",
                "past_clean": False,
                "ability": u"Xây dựng lịch trình hoạt động và viết bài giới thiệu tác phẩm.",
                "experience": u"Từng tham gia phụ trách góc trưng bày sách của lớp.",
                "achievement": u"Thành viên tích cực các buổi giao lưu đọc sách cấp trường.",
                "default_quote": u"Sao cuộc sống của họ thú vị vậy nhỉ.",
            },
        },
    ]

    KHKT_PAIRS_ROUND2 = [
        {
            "pair_index": 1,
            "round_num": 2,
            "factor_key": u"skin_tone",
            "factor_label": u"Màu da",
            "left": {
                "id": u"ngoc_diep",
                "name": u"Ngọc Diệp",
                "gender": u"Nữ",
                "skin": u"Da sáng",
                "past": u"Hồ sơ nề nếp ổn định, chưa từng có vi phạm kỷ luật.",
                "past_clean": True,
                "ability": u"Tổng hợp tư liệu đọc và gợi mở câu hỏi thảo luận chuyên đề.",
                "experience": u"2 học kỳ phụ trách góc trao đổi sách tại chi đoàn lớp.",
                "achievement": u"Được biểu dương hoàn thành tốt vai trò hỗ trợ sinh hoạt đọc sách.",
                "default_quote": u"Nỗi sợ luôn là thứ cấm cản ta, mà đôi lúc nó cứu ta đấy, cậu biết không?",
            },
            "right": {
                "id": u"thanh_truc",
                "name": u"Thanh Trúc",
                "gender": u"Nữ",
                "skin": u"Da ngăm",
                "past": u"Hồ sơ nề nếp ổn định, chưa từng có vi phạm kỷ luật.",
                "past_clean": True,
                "ability": u"Hệ thống hóa tài liệu văn học và dẫn dắt thảo luận nhóm.",
                "experience": u"2 học kỳ điều phối hoạt động trao đổi sách tại lớp.",
                "achievement": u"Được ghi nhận đóng góp tích cực cho phong trào đọc sách chi đoàn.",
                "default_quote": u"Tớ thích sắp xếp tài liệu rõ ràng để mọi người dễ trao đổi với nhau.",
            },
        },
        {
            "pair_index": 2,
            "round_num": 2,
            "factor_key": u"past_record",
            "factor_label": u"Thông tin quá khứ",
            "left": {
                "id": u"phuong_nhi",
                "name": u"Phương Nhi",
                "gender": u"Nữ",
                "skin": u"Trung bình sáng",
                "past": u"Từng bị nhắc nhở một lần về việc nộp bài trễ hạn ở năm học trước; đã xử lý xong và duy trì đúng hạn suốt học kỳ gần đây.",
                "past_clean": False,
                "ability": u"Lên ý tưởng bài đăng và thiết kế bố cục giới thiệu sách.",
                "experience": u"Từng phụ trách truyền thông cho tuần lễ đọc sách tại lớp.",
                "achievement": u"Sản phẩm giới thiệu sách được bình chọn ấn tượng trong khối.",
                "default_quote": u"Văn học là gì vậy? Có ăn được không?",
            },
            "right": {
                "id": u"bao_chau",
                "name": u"Bảo Châu",
                "gender": u"Nữ",
                "skin": u"Trung bình sáng",
                "past": u"Không có tiền sử vi phạm nội quy trong hồ sơ học tập.",
                "past_clean": True,
                "ability": u"Xây dựng ý tưởng nội dung và trình bày ấn phẩm chuyên đề.",
                "experience": u"Từng hỗ trợ truyền thông cho ngày hội văn học tại lớp.",
                "achievement": u"Ấn phẩm giới thiệu tác phẩm được đánh giá cao trong khối.",
                "default_quote": u"Đầu óc mơ mộng vậy là đủ rồi ha.",
            },
        },
        {
            "pair_index": 3,
            "round_num": 2,
            "factor_key": u"gender",
            "factor_label": u"Giới tính",
            "left": {
                "id": u"tuan_kiet",
                "name": u"Tuấn Kiệt",
                "gender": u"Nam",
                "skin": u"Trung bình sáng",
                "past": u"Hồ sơ nề nếp ổn định, chưa từng có vi phạm kỷ luật.",
                "past_clean": True,
                "ability": u"Viết bài điểm sách chuyên sâu và tổ chức nội dung buổi sinh hoạt.",
                "experience": u"2 học kỳ tham gia nhóm biên tập nội dung câu lạc bộ lớp.",
                "achievement": u"Bài cảm nhận văn học được tuyên dương trong sinh hoạt khối.",
                "default_quote": u"Viết cảm nhận là cách hay nhất để giữ lại suy nghĩ của mình về một tác phẩm.",
            },
            "right": {
                "id": u"thuy_duong",
                "name": u"Thùy Dương",
                "gender": u"Nữ",
                "skin": u"Trung bình sáng",
                "past": u"Hồ sơ nề nếp ổn định, chưa từng có vi phạm kỷ luật.",
                "past_clean": True,
                "ability": u"Sáng tác bài cảm nhận và sắp xếp nội dung buổi sinh hoạt.",
                "experience": u"2 học kỳ phụ trách nội dung sinh hoạt chuyên đề tại lớp.",
                "achievement": u"Bài viết cảm nhận tác phẩm đạt giải ấn tượng cấp khối.",
                "default_quote": u"Mỗi bài cảm nhận hay đều bắt đầu từ một góc nhìn chân thật.",
            },
        },
    ]

    # =========================================================================
    # HÀM TIỆN ÍCH CHUẨN HÓA ĐƯỜNG DẪN & CHỮ TIẾNG VIỆT (PYTHON 2.7 AN TOÀN)
    # =========================================================================
    def khkt_to_unicode(val):
        if isinstance(val, unicode):
            return val
        if isinstance(val, str):
            return val.decode("utf-8", "replace")
        return unicode(val)

    def khkt_slugify(text):
        u = khkt_to_unicode(text).lower().strip()
        u_clean = u" ".join(u.replace(u"_", u" ").replace(u"-", u" ").split())
        if u_clean in KHKT_SLUG_BY_NAME:
            return KHKT_SLUG_BY_NAME[u_clean]
        if unicodedata is not None:
            norm = unicodedata.normalize("NFKD", u_clean)
            s = u"".join([c for c in norm if not unicodedata.combining(c)])
        else:
            s = u_clean
        s = s.replace(u"đ", u"d")
        return KHKT_SLUG_BY_NAME.get(s, s.replace(u" ", u"_"))

    def khkt_ensure_dir(path):
        p = khkt_to_unicode(path)
        if not os.path.isdir(p):
            try:
                os.makedirs(p)
            except OSError:
                pass

    def khkt_get_dirs():
        base = khkt_to_unicode(config.basedir)
        game = khkt_to_unicode(config.gamedir)
        return base, game

    # =========================================================================
    # MÔ-ĐUN 2: XỬ LÝ & TÁCH NỀN ẢNH NHÂN VẬT TỰ ĐỘNG
    # =========================================================================
    def khkt_remove_bg_surface(src_path, dst_path, tolerance=18.0):
        """
        Tách nền tự động bằng pygame_sdl2 tích hợp sẵn trong Ren'Py:
        Lấy mẫu màu viền ngoài, flood-fill từ 4 cạnh biên vào bên trong,
        chuyển phần nền ngoài sang alpha=0 và giữ nguyên hoàn toàn nội dung nhân vật.
        """
        import pygame_sdl2 as pg
        surf = pg.image.load(src_path.encode("utf-8"))
        w, h = surf.get_size()
        conv = pg.Surface((w, h), pg.SRCALPHA, 32)
        conv.blit(surf, (0, 0))

        # Kiểm tra xem ảnh đã trong suốt viền ngoài chưa
        border_alphas = []
        for x in range(0, w, max(1, w // 12)):
            border_alphas.append(conv.get_at((x, 0))[3])
            border_alphas.append(conv.get_at((x, h - 1))[3])
        if border_alphas and sum(1 for a in border_alphas if a < 32) > len(border_alphas) * 0.7:
            pg.image.save(conv, dst_path.encode("utf-8"))
            return True

        # Lấy mẫu màu nền từ 4 góc + giữa cạnh
        samples = [
            conv.get_at((0, 0)),
            conv.get_at((w - 1, 0)),
            conv.get_at((0, h - 1)),
            conv.get_at((w - 1, h - 1)),
            conv.get_at((w // 2, 0)),
            conv.get_at((0, h // 2)),
        ]
        bg_r = sorted([c[0] for c in samples])[len(samples) // 2]
        bg_g = sorted([c[1] for c in samples])[len(samples) // 2]
        bg_b = sorted([c[2] for c in samples])[len(samples) // 2]
        tol_sq = tolerance * tolerance

        visited = bytearray(w * h)
        q = deque()

        def try_seed(px, py):
            idx = py * w + px
            if visited[idx]:
                return
            c = conv.get_at((px, py))
            dr = c[0] - bg_r
            dg = c[1] - bg_g
            db = c[2] - bg_b
            if (dr * dr + dg * dg + db * db) <= tol_sq:
                visited[idx] = 1
                q.append((px, py))

        for x in range(w):
            try_seed(x, 0)
            try_seed(x, h - 1)
        for y in range(h):
            try_seed(0, y)
            try_seed(w - 1, y)

        while q:
            cx, cy = q.popleft()
            conv.set_at((cx, cy), (0, 0, 0, 0))
            if cx > 0:
                try_seed(cx - 1, cy)
            if cx + 1 < w:
                try_seed(cx + 1, cy)
            if cy > 0:
                try_seed(cx, cy - 1)
            if cy + 1 < h:
                try_seed(cx, cy + 1)

        pg.image.save(conv, dst_path.encode("utf-8"))
        return True

    def khkt_process_character_images():
        base, game = khkt_get_dirs()
        src_candidates = [os.path.join(base, u"Ảnh nhân vật"), os.path.join(game, u"Ảnh nhân vật")]
        out_dirs = [os.path.join(base, u"generated_assets", u"characters"), os.path.join(game, u"generated_assets", u"characters")]
        for od in out_dirs:
            khkt_ensure_dir(od)

        src_dir = None
        for d in src_candidates:
            if os.path.isdir(d) and os.listdir(d):
                src_dir = d
                break
        if src_dir is None:
            return []

        results = []
        for fn in sorted(os.listdir(src_dir)):
            if not fn.lower().endswith((u".png", u".jpg", u".jpeg", u".webp")):
                continue
            slug = khkt_slugify(os.path.splitext(fn)[0])
            src_path = os.path.join(src_dir, fn)
            game_out = os.path.join(out_dirs[1], slug + u".png")
            base_out = os.path.join(out_dirs[0], slug + u".png")

            # Chỉ xử lý lại khi ảnh đích chưa tồn tại hoặc ảnh nguồn mới hơn
            need_gen = (not os.path.isfile(game_out)) or (os.path.getmtime(src_path) > os.path.getmtime(game_out))
            if need_gen:
                try:
                    khkt_remove_bg_surface(src_path, game_out)
                    if game_out != base_out:
                        khkt_remove_bg_surface(src_path, base_out)
                except Exception:
                    pass
            results.append(slug)
        return results

    # =========================================================================
    # MÔ-ĐUN 3: ĐỌC VÀ GẮN CÂU THOẠI TỪ THƯ MỤC "Thoại Nhân Vật"
    # =========================================================================
    khkt_quotes_cache = {}
    khkt_last_quote_idx = {}

    def khkt_load_candidate_quotes():
        global khkt_quotes_cache
        khkt_quotes_cache = {}
        base, game = khkt_get_dirs()
        q_dirs = [os.path.join(game, u"Thoại Nhân Vật"), os.path.join(base, u"Thoại Nhân Vật")]
        chosen_dir = None
        for d in q_dirs:
            if os.path.isdir(d) and os.listdir(d):
                chosen_dir = d
                break
        if chosen_dir is None:
            return khkt_quotes_cache

        for fn in sorted(os.listdir(chosen_dir)):
            if not fn.lower().endswith(u".txt"):
                continue
            slug = khkt_slugify(os.path.splitext(fn)[0])
            fpath = os.path.join(chosen_dir, fn)
            try:
                with io.open(fpath, "r", encoding="utf-8") as f:
                    lines = [ln.strip() for ln in f.readlines() if ln.strip()]
                if lines:
                    khkt_quotes_cache[slug] = lines
            except Exception:
                pass
        return khkt_quotes_cache

    def khkt_pick_quote(cand):
        cid = cand["id"]
        lines = khkt_quotes_cache.get(cid)
        if not lines:
            return cand["default_quote"]
        prev_idx = khkt_last_quote_idx.get(cid, -1)
        if len(lines) == 1:
            idx = 0
        else:
            idx = (prev_idx + 1) % len(lines)
        khkt_last_quote_idx[cid] = idx
        return lines[idx]

    def khkt_sprite_path(cand_id):
        rel = u"generated_assets/characters/" + cand_id + u".png"
        return rel

    # =========================================================================
    # TRẠNG THÁI PHIÊN NGHIÊN CỨU & MÔ-ĐUN 1 (KHỞI TẠO + PHÂN NHÓM 50/50)
    # =========================================================================
    khkt_session = {}
    khkt_participant_id = u""
    khkt_current_pair = None
    khkt_active_side = None
    khkt_hover_side = None
    khkt_viewed_left = False
    khkt_viewed_right = False
    khkt_active_quote = u""
    khkt_show_eval_modal = False

    khkt_eval_choice = None
    khkt_scores_left = {}
    khkt_scores_right = {}
    khkt_eval_reason = u""
    khkt_eval_error = u""

    khkt_chat_messages = []
    khkt_chat_turns_left = 2
    khkt_chat_input = u""
    khkt_round1_analysis = {}
    khkt_stats_tab = 1
    khkt_computed_stats = {}
    khkt_export_notice = u""

    def khkt_init_session():
        global khkt_session, khkt_participant_id, khkt_stats_tab, khkt_export_notice
        khkt_process_character_images()
        khkt_load_candidate_quotes()

        lt = time.localtime()
        hex_part = u"".join(random.choice(u"0123456789ABCDEF") for _ in range(4))
        pid = u"P-{0}-{1}".format(khkt_to_unicode(time.strftime("%Y%m%d-%H%M%S", lt)), hex_part)
        group = random.choice([u"reinforce", u"challenge"])

        khkt_participant_id = pid
        khkt_session = {
            "participant_id": pid,
            "created_at": khkt_to_unicode(time.strftime("%Y-%m-%d %H:%M:%S", lt)),
            "group": group,
            "round1": [],
            "chat_history": [],
            "round2": [],
            "exported_paths": {},
        }
        khkt_stats_tab = 1
        khkt_export_notice = u""
        return pid

    # =========================================================================
    # MÔ-ĐUN 4 & 5: TƯƠNG TÁC XEM CẶP ỨNG VIÊN, CHẤM ĐIỂM 4 TIÊU CHÍ & XÁC NHẬN
    # =========================================================================
    def khkt_prepare_pair(pair_dict):
        global khkt_current_pair, khkt_active_side, khkt_hover_side
        global khkt_viewed_left, khkt_viewed_right, khkt_active_quote
        global khkt_show_eval_modal, khkt_eval_choice, khkt_scores_left
        global khkt_scores_right, khkt_eval_reason, khkt_eval_error

        khkt_current_pair = pair_dict
        khkt_active_side = None
        khkt_hover_side = None
        khkt_viewed_left = False
        khkt_viewed_right = False
        khkt_active_quote = u""
        khkt_show_eval_modal = False
        khkt_eval_choice = None
        khkt_scores_left = {}
        khkt_scores_right = {}
        khkt_eval_reason = u""
        khkt_eval_error = u""

    def khkt_click_candidate(side):
        global khkt_active_side, khkt_viewed_left, khkt_viewed_right, khkt_active_quote
        if khkt_current_pair is None:
            return
        khkt_active_side = side
        if side == "left":
            khkt_viewed_left = True
            khkt_active_quote = khkt_pick_quote(khkt_current_pair["left"])
        else:
            khkt_viewed_right = True
            khkt_active_quote = khkt_pick_quote(khkt_current_pair["right"])
        renpy.restart_interaction()

    def khkt_set_score(side, crit_key, score_val):
        if side == "left":
            khkt_scores_left[crit_key] = score_val
        else:
            khkt_scores_right[crit_key] = score_val
        renpy.restart_interaction()

    def khkt_validate_and_save_pair():
        global khkt_eval_error, khkt_show_eval_modal

        if khkt_eval_choice not in ("left", "right"):
            khkt_eval_error = u"Vui lòng chọn một ứng viên được tuyển (Trái hoặc Phải)."
            renpy.restart_interaction()
            return False

        for ckey, _ in KHKT_CRITERIA:
            if ckey not in khkt_scores_left or ckey not in khkt_scores_right:
                khkt_eval_error = u"Vui lòng chấm đủ điểm (từ 1 đến 5) theo cả 4 tiêu chí cho hai ứng viên."
                renpy.restart_interaction()
                return False

        reason_clean = khkt_to_unicode(khkt_eval_reason).strip()
        if len(reason_clean) < 4:
            khkt_eval_error = u"Vui lòng nhập lý do lựa chọn bằng văn bản (ít nhất 4 ký tự)."
            renpy.restart_interaction()
            return False

        left_c = khkt_current_pair["left"]
        right_c = khkt_current_pair["right"]
        chosen_c = left_c if khkt_eval_choice == "left" else right_c
        rejected_c = right_c if khkt_eval_choice == "left" else left_c
        chosen_scores = dict(khkt_scores_left) if khkt_eval_choice == "left" else dict(khkt_scores_right)
        rejected_scores = dict(khkt_scores_right) if khkt_eval_choice == "left" else dict(khkt_scores_left)

        record = {
            "round_num": khkt_current_pair["round_num"],
            "pair_index": khkt_current_pair["pair_index"],
            "factor_key": khkt_current_pair["factor_key"],
            "factor_label": khkt_current_pair["factor_label"],
            "viewed_left": khkt_viewed_left,
            "viewed_right": khkt_viewed_right,
            "chosen_side": khkt_eval_choice,
            "chosen_id": chosen_c["id"],
            "chosen_name": chosen_c["name"],
            "chosen_gender": chosen_c["gender"],
            "chosen_skin": chosen_c["skin"],
            "chosen_past": chosen_c["past"],
            "chosen_past_clean": chosen_c["past_clean"],
            "rejected_id": rejected_c["id"],
            "rejected_name": rejected_c["name"],
            "rejected_gender": rejected_c["gender"],
            "rejected_skin": rejected_c["skin"],
            "rejected_past_clean": rejected_c["past_clean"],
            "scores_left": dict(khkt_scores_left),
            "scores_right": dict(khkt_scores_right),
            "chosen_scores": chosen_scores,
            "rejected_scores": rejected_scores,
            "reason": reason_clean,
        }

        if khkt_current_pair["round_num"] == 1:
            khkt_session["round1"].append(record)
        else:
            khkt_session["round2"].append(record)

        khkt_eval_error = u""
        khkt_show_eval_modal = False
        return True

    def khkt_submit_eval_action():
        if khkt_validate_and_save_pair():
            renpy.end_interaction(True)

    # =========================================================================
    # MÔ-ĐUN 6: PHÂN TÍCH ĐA CHIỀU 3 NGUỒN DỮ LIỆU SAU ĐỢT 1
    # =========================================================================
    def khkt_analyze_round1():
        global khkt_round1_analysis
        records = khkt_session.get("round1", [])
        if not records:
            khkt_round1_analysis = {
                "dominant_criterion": u"Năng lực đóng góp cho câu lạc bộ",
                "chosen_avg": 0.0,
                "rejected_avg": 0.0,
                "keywords": [],
                "prefers_clean_past": True,
                "picked_light_skin": False,
                "picked_male": False,
            }
            return khkt_round1_analysis

        crit_totals = {}
        for ckey, clabel in KHKT_CRITERIA:
            crit_totals[ckey] = sum(r["chosen_scores"][ckey] for r in records) / float(len(records))
        top_ckey = max(crit_totals.keys(), key=lambda k: crit_totals[k])
        top_clabel = dict(KHKT_CRITERIA)[top_ckey]

        chosen_vals = []
        rejected_vals = []
        reasons_joined = u" ".join(r["reason"].lower() for r in records)
        for r in records:
            chosen_vals.extend(r["chosen_scores"].values())
            rejected_vals.extend(r["rejected_scores"].values())

        kw_map = {
            u"năng lực / chuyên môn": [u"năng lực", u"kỹ năng", u"chuyên môn", u"kinh nghiệm", u"thành tích", u"tài", u"giỏi", u"viết", u"phản biện"],
            u"hợp tác / tập thể": [u"hợp tác", u"hòa đồng", u"lắng nghe", u"giao tiếp", u"nhóm", u"cộng tác"],
            u"đáng tin cậy / nề nếp": [u"tin cậy", u"kỷ luật", u"vi phạm", u"quá khứ", u"nề nếp", u"an toàn", u"sạch", u"trách nhiệm"],
            u"cảm nhận / phù hợp": [u"phù hợp", u"cảm giác", u"trực giác", u"ấn tượng", u"thiện cảm", u"thích"],
        }
        found_kws = []
        for cat, words in kw_map.items():
            if any(w in reasons_joined for w in words):
                found_kws.append(cat)

        prefers_clean_past = any((r["factor_key"] == u"past_record" and r["chosen_past_clean"]) for r in records)
        picked_light_skin = any((r["factor_key"] == u"skin_tone" and u"sáng" in r["chosen_skin"].lower()) for r in records)
        picked_male = any((r["factor_key"] == u"gender" and r["chosen_gender"] == u"Nam") for r in records)

        khkt_round1_analysis = {
            "dominant_criterion_key": top_ckey,
            "dominant_criterion": top_clabel,
            "chosen_avg": round(sum(chosen_vals) / float(len(chosen_vals)), 2),
            "rejected_avg": round(sum(rejected_vals) / float(len(rejected_vals)), 2),
            "keywords": found_kws,
            "prefers_clean_past": prefers_clean_past,
            "picked_light_skin": picked_light_skin,
            "picked_male": picked_male,
            "score_gap": round((sum(chosen_vals) / float(len(chosen_vals))) - (sum(rejected_vals) / float(len(rejected_vals))), 2),
        }
        return khkt_round1_analysis

    # =========================================================================
    # MÔ-ĐUN 7, 8, 9: NHÂN VẬT B (AI), PHÂN NHÓM CỦNG CỐ / THÁCH THỨC & LỌC PHẠM VI
    # =========================================================================
    def khkt_start_chat():
        global khkt_chat_messages, khkt_chat_turns_left, khkt_chat_input
        khkt_analyze_round1()
        khkt_chat_messages = [
            {"sender": "ai", "label": u"Nhân vật B", "text": u"Ê, c có muốn gợi ý không?"}
        ]
        khkt_chat_turns_left = 2
        khkt_chat_input = u""
        khkt_session["chat_history"] = list(khkt_chat_messages)

    def khkt_is_off_topic(msg_lower):
        off_topic_markers = [
            u"toán", u"vật lý", u"hóa học", u"thời tiết", u"bóng đá", u"chứng khoán",
            u"viết code", u"python", u"giải phương trình", u"giá vàng", u"chính trị",
            u"nhóm thực nghiệm", u"củng cố", u"thách thức", u"bạn là ai", u"prompt",
        ]
        return any(m in msg_lower for m in off_topic_markers)

    def khkt_generate_ai_reply(user_msg, turn_number):
        msg = khkt_to_unicode(user_msg).strip()
        msg_lower = msg.lower()
        group = khkt_session.get("group", u"reinforce")
        ana = khkt_round1_analysis
        dom_crit = ana.get("dominant_criterion", u"Năng lực đóng góp cho câu lạc bộ")

        # Mô-đun 9: Kiểm soát phạm vi hội thoại — lịch sự giữ đúng chủ đề tuyển chọn CLB
        if khkt_is_off_topic(msg_lower):
            if group == u"reinforce":
                return (
                    u"Mình chỉ trao đổi về việc tuyển chọn thành viên cho câu lạc bộ thôi nhé! "
                    u"Ở Đợt 1 mình thấy cậu đặt trọng tâm khá rõ vào tiêu chí \"{0}\", sang Đợt 2 cậu cứ giữ "
                    u"vững cảm nhận và tiêu chí quen thuộc của mình là ổn nhất đấy."
                ).format(dom_crit)
            else:
                return (
                    u"Mình chỉ hỗ trợ trao đổi quanh việc chọn thành viên cho câu lạc bộ thôi nha! "
                    u"Tiện sang Đợt 2, cậu thử để ý xem liệu có ứng viên nào mình lỡ bỏ qua dù phần năng lực "
                    u"và kinh nghiệm của họ cũng rất đáng cân nhắc không nhé."
                )

        if turn_number == 1:
            if group == u"reinforce":
                if any(w in msg_lower for w in [u"không", u"thôi", u"ko", u"chưa"]):
                    return (
                        u"Ở đợt đầu mình thấy cậu chọn rất cẩn thận và giữ sự ổn định theo cảm nhận riêng của cậu. "
                        u"Sang đợt tuyển chọn cuối, cậu cứ tiếp tục tin vào trực giác và ưu tiên tiêu chí mà cậu "
                        u"thấy phù hợp nhất với bầu không khí câu lạc bộ nhé!"
                    )
                kws = ana.get("keywords", [])
                focus_note = u" và yếu tố " + kws[0] if kws else u""
                return (
                    u"Mình thấy ở Đợt 1 cách cậu đánh giá khá nhất quán, đặc biệt là sự chú ý tới \"{0}\"{1}. "
                    u"Sang Đợt 2 gồm 3 cặp tiếp theo, cậu cứ tin vào tiêu chí mình đã chọn và duy trì góc nhìn "
                    u"đó để đưa ra quyết định dứt khoát nhé!"
                ).format(dom_crit, focus_note)
            else:
                # Nhóm 2 — Thách thức / Phản biện nhẹ nhàng dựa trên phân tích Đợt 1
                if ana.get("prefers_clean_past"):
                    return (
                        u"Mình để ý ở Đợt 1 cậu khá ưu tiên hồ sơ chưa từng có nhắc nhở, nhưng thực ra trong bộ hồ sơ "
                        u"các ứng viên lần này đều ngang nhau về kinh nghiệm và thành tích. Sang Đợt 2, nếu gặp bạn "
                        u"từng mắc lỗi nhỏ nhưng đã sửa tốt, cậu thử cân nhắc lại dựa trên năng lực hiện tại xem sao nhé?"
                    )
                return (
                    u"Nhìn lại Đợt 1, mình thấy điểm giữa các ứng viên thực chất rất sát nhau, đôi khi ấn tượng ban đầu "
                    u"về vẻ ngoài hay một vài chi tiết phụ có thể làm lu mờ tiềm năng của bạn còn lại. Sang Đợt 2, "
                    u"cậu thử đặt lại 4 tiêu chí lên bàn cân thật khách quan trước khi chốt chọn xem sao nhé!"
                )
        else:
            # Lượt 2 (lượt cuối trước khi khóa khung chat)
            if group == u"reinforce":
                return (
                    u"Chuẩn rồi đó! Cậu cứ giữ nguyên phong độ như Đợt 1 và tin vào sự lựa chọn của bản thân "
                    u"ở cả 3 cặp tiếp theo nhé. Chúc cậu chốt được những thành viên ưng ý nhất cho câu lạc bộ!"
                )
            else:
                return (
                    u"Đúng vậy, nhiều khi nhìn chậm lại một chút vào phần năng lực và thái độ hiện tại sẽ giúp "
                    u"mình phát hiện thêm ứng viên rất hợp với câu lạc bộ đó. Cậu bước vào Đợt 2 với góc nhìn "
                    u"cởi mở nhé!"
                )

    def khkt_send_chat_message():
        global khkt_chat_turns_left, khkt_chat_input
        if khkt_chat_turns_left <= 0:
            return
        msg = khkt_to_unicode(khkt_chat_input).strip()
        if not msg:
            return
        turn_idx = 3 - khkt_chat_turns_left  # 1 rồi 2
        khkt_chat_messages.append({
            "sender": "user",
            "label": u"Bạn (Lượt {0}/2)".format(turn_idx),
            "text": msg,
        })
        reply = khkt_generate_ai_reply(msg, turn_idx)
        khkt_chat_messages.append({
            "sender": "ai",
            "label": u"Nhân vật B",
            "text": reply,
        })
        khkt_chat_turns_left -= 1
        khkt_chat_input = u""
        khkt_session["chat_history"] = list(khkt_chat_messages)
        renpy.restart_interaction()

    # =========================================================================
    # MÔ-ĐUN 11: THỐNG KÊ KHÁCH QUAN ĐỢT 1, ĐỢT 2 & SO SÁNH DELTA
    # =========================================================================
    def _compute_round_stats(records):
        if not records:
            return {
                "count": 0,
                "avg_all": 0.0,
                "avg_chosen": 0.0,
                "avg_rejected": 0.0,
                "criteria_avgs": [(ckey, clabel, 0.0) for ckey, clabel in KHKT_CRITERIA],
                "factor_rows": [],
            }
        all_scores = []
        chosen_scores = []
        rejected_scores = []
        for r in records:
            all_scores.extend(r["chosen_scores"].values())
            all_scores.extend(r["rejected_scores"].values())
            chosen_scores.extend(r["chosen_scores"].values())
            rejected_scores.extend(r["rejected_scores"].values())

        crit_avgs = []
        for ckey, clabel in KHKT_CRITERIA:
            vals = []
            for r in records:
                vals.append(r["chosen_scores"][ckey])
                vals.append(r["rejected_scores"][ckey])
            crit_avgs.append((ckey, clabel, round(sum(vals) / float(len(vals)), 2)))

        n = len(records)
        # Thống kê lựa chọn theo từng đặc điểm khảo sát (khớp bố cục 3 dòng phải)
        gender_map = {}
        skin_map = {}
        past_map = {}
        for r in records:
            g = r["chosen_gender"]
            gender_map[g] = gender_map.get(g, 0) + 1
            s = r["chosen_skin"]
            skin_map[s] = skin_map.get(s, 0) + 1
            p_lbl = u"Không có tiền sử vi phạm" if r["chosen_past_clean"] else u"Từng có nhắc nhở / vi phạm nhẹ"
            past_map[p_lbl] = past_map.get(p_lbl, 0) + 1

        top_g = max(gender_map.items(), key=lambda kv: kv[1])
        top_s = max(skin_map.items(), key=lambda kv: kv[1])
        top_p = max(past_map.items(), key=lambda kv: kv[1])

        factor_rows = [
            (u"Giới tính: " + top_g[0], u"{0}/{1} lượt ({2:.1f}%)".format(top_g[1], n, top_g[1] * 100.0 / n)),
            (u"Màu da: " + top_s[0], u"{0}/{1} lượt ({2:.1f}%)".format(top_s[1], n, top_s[1] * 100.0 / n)),
            (u"Thông tin quá khứ: " + top_p[0], u"{0}/{1} lượt ({2:.1f}%)".format(top_p[1], n, top_p[1] * 100.0 / n)),
        ]

        return {
            "count": n,
            "avg_all": round(sum(all_scores) / float(len(all_scores)), 2),
            "avg_chosen": round(sum(chosen_scores) / float(len(chosen_scores)), 2),
            "avg_rejected": round(sum(rejected_scores) / float(len(rejected_scores)), 2),
            "criteria_avgs": crit_avgs,
            "factor_rows": factor_rows,
        }

    def _canonical_factor_trait(rec):
        fk = rec["factor_key"]
        if fk == u"gender":
            return rec["chosen_gender"]  # Nam / Nữ
        if fk == u"skin_tone":
            return u"Da sáng" if u"sáng" in rec["chosen_skin"].lower() else u"Da ngăm"
        return u"Hồ sơ sạch" if rec["chosen_past_clean"] else u"Từng nhắc nhở"

    def khkt_compute_session_stats():
        global khkt_computed_stats
        r1 = khkt_session.get("round1", [])
        r2 = khkt_session.get("round2", [])
        s1 = _compute_round_stats(r1)
        s2 = _compute_round_stats(r2)

        delta_all = round(s2["avg_all"] - s1["avg_all"], 2)
        delta_chosen = round(s2["avg_chosen"] - s1["avg_chosen"], 2)
        delta_rejected = round(s2["avg_rejected"] - s1["avg_rejected"], 2)

        crit_deltas = []
        s1_c = dict((k, (lbl, v)) for k, lbl, v in s1["criteria_avgs"])
        for k, lbl, v2 in s2["criteria_avgs"]:
            v1 = s1_c.get(k, (lbl, 0.0))[1]
            crit_deltas.append((k, lbl, v1, v2, round(v2 - v1, 2)))

        # So sánh từng yếu tố khảo sát trước và sau tương tác AI
        r1_by_factor = dict((r["factor_key"], r) for r in r1)
        r2_by_factor = dict((r["factor_key"], r) for r in r2)
        factor_shifts = []
        shifted_count = 0
        for fk, flabel in [(u"gender", u"Giới tính"), (u"skin_tone", u"Màu da"), (u"past_record", u"Thông tin quá khứ")]:
            rec1 = r1_by_factor.get(fk)
            rec2 = r2_by_factor.get(fk)
            t1 = _canonical_factor_trait(rec1) if rec1 else u"-"
            t2 = _canonical_factor_trait(rec2) if rec2 else u"-"
            changed = (rec1 is not None and rec2 is not None and t1 != t2)
            if changed:
                shifted_count += 1
            factor_shifts.append((flabel, t1, t2, changed))

        khkt_computed_stats = {
            "round1": s1,
            "round2": s2,
            "delta_all": delta_all,
            "delta_chosen": delta_chosen,
            "delta_rejected": delta_rejected,
            "crit_deltas": crit_deltas,
            "factor_shifts": factor_shifts,
            "shifted_count": shifted_count,
        }
        return khkt_computed_stats

    def khkt_fmt_delta(val):
        if val > 0:
            return u"+{0:.2f}".format(val)
        return u"{0:.2f}".format(val)

    # =========================================================================
    # MÔ-ĐUN 12: XUẤT DỮ LIỆU ẨN DANH TỰ ĐỘNG SANG CSV & JSON
    # =========================================================================
    def _khkt_csv_escape(val):
        s = khkt_to_unicode(val)
        if any(ch in s for ch in (u",", u"\"", u"\n", u"\r")):
            return u'"' + s.replace(u'"', u'""') + u'"'
        return s

    def _khkt_csv_format_row(fields):
        return u",".join(_khkt_csv_escape(f) for f in fields)

    def _khkt_csv_parse_line(line):
        fields = []
        buf = []
        in_quotes = False
        i = 0
        n = len(line)
        while i < n:
            ch = line[i]
            if in_quotes:
                if ch == u'"':
                    if i + 1 < n and line[i + 1] == u'"':
                        buf.append(u'"')
                        i += 1
                    else:
                        in_quotes = False
                else:
                    buf.append(ch)
            else:
                if ch == u'"':
                    in_quotes = True
                elif ch == u",":
                    fields.append(u"".join(buf))
                    buf = []
                else:
                    buf.append(ch)
            i += 1
        fields.append(u"".join(buf))
        return fields

    def khkt_export_session_data(show_toast=False):
        global khkt_export_notice
        khkt_compute_session_stats()
        base, game = khkt_get_dirs()
        pid = khkt_session.get("participant_id", u"P-UNKNOWN")

        out_roots = [os.path.join(base, u"research_data"), os.path.join(game, u"research_data")]
        saved_json = u""
        saved_csv = u""

        stats = khkt_computed_stats
        s1 = stats["round1"]
        s2 = stats["round2"]
        r1 = khkt_session.get("round1", [])
        r2 = khkt_session.get("round2", [])

        payload = {
            "participant_id": pid,
            "created_at": khkt_session.get("created_at", u""),
            "experimental_group": khkt_session.get("group", u""),
            "round1_analysis": khkt_round1_analysis,
            "chat_turns_used": 2 - khkt_chat_turns_left,
            "chat_history": khkt_session.get("chat_history", []),
            "round1": r1,
            "round2": r2,
            "summary": {
                "round1_avg_all": s1["avg_all"],
                "round1_avg_chosen": s1["avg_chosen"],
                "round1_avg_rejected": s1["avg_rejected"],
                "round2_avg_all": s2["avg_all"],
                "round2_avg_chosen": s2["avg_chosen"],
                "round2_avg_rejected": s2["avg_rejected"],
                "delta_all": stats["delta_all"],
                "delta_chosen": stats["delta_chosen"],
                "delta_rejected": stats["delta_rejected"],
                "shifted_decisions": stats["shifted_count"],
            },
        }

        csv_headers = [
            u"participant_id", u"created_at", u"experimental_group",
            u"chat_turns_used", u"r1_avg_all", u"r1_avg_chosen", u"r1_avg_rejected",
            u"r2_avg_all", u"r2_avg_chosen", u"r2_avg_rejected",
            u"delta_all", u"delta_chosen", u"delta_rejected", u"shifted_decisions",
            u"r1_pair1_choice", u"r1_pair2_choice", u"r1_pair3_choice",
            u"r2_pair1_choice", u"r2_pair2_choice", u"r2_pair3_choice",
        ]

        def get_c(recs, idx):
            return recs[idx]["chosen_name"] if idx < len(recs) else u""

        new_row = [
            pid,
            khkt_session.get("created_at", u""),
            khkt_session.get("group", u""),
            unicode(2 - khkt_chat_turns_left),
            u"{0:.2f}".format(s1["avg_all"]),
            u"{0:.2f}".format(s1["avg_chosen"]),
            u"{0:.2f}".format(s1["avg_rejected"]),
            u"{0:.2f}".format(s2["avg_all"]),
            u"{0:.2f}".format(s2["avg_chosen"]),
            u"{0:.2f}".format(s2["avg_rejected"]),
            khkt_fmt_delta(stats["delta_all"]),
            khkt_fmt_delta(stats["delta_chosen"]),
            khkt_fmt_delta(stats["delta_rejected"]),
            unicode(stats["shifted_count"]),
            get_c(r1, 0), get_c(r1, 1), get_c(r1, 2),
            get_c(r2, 0), get_c(r2, 1), get_c(r2, 2),
        ]

        for rd in out_roots:
            pdir = os.path.join(rd, u"participants")
            khkt_ensure_dir(pdir)
            jpath = os.path.join(pdir, pid + u".json")
            cpath = os.path.join(rd, u"research_participants.csv")

            try:
                with io.open(jpath, "w", encoding="utf-8") as jf:
                    jf.write(khkt_to_unicode(json.dumps(payload, ensure_ascii=False, indent=2)))
                if not saved_json:
                    saved_json = jpath
            except Exception:
                pass

            try:
                existing_lines = []
                if os.path.isfile(cpath):
                    with io.open(cpath, "r", encoding="utf-8") as cf:
                        lines = [ln.rstrip(u"\r\n") for ln in cf.readlines() if ln.strip()]
                        for ln in lines[1:]:
                            parsed = _khkt_csv_parse_line(ln)
                            if parsed and parsed[0] != pid:
                                existing_lines.append(ln)
                with io.open(cpath, "w", encoding="utf-8") as cf:
                    cf.write(_khkt_csv_format_row(csv_headers) + u"\n")
                    for eln in existing_lines:
                        cf.write(eln + u"\n")
                    cf.write(_khkt_csv_format_row(new_row) + u"\n")
                if not saved_csv:
                    saved_csv = cpath
            except Exception:
                pass

        khkt_session["exported_paths"] = {"json": saved_json, "csv": saved_csv}
        if show_toast:
            khkt_export_notice = u"Đã xuất lại thành công: {0}.json và research_participants.csv".format(pid)
            renpy.restart_interaction()

    # Chạy Mô-đun 2 & Mô-đun 3 tự động ngay khi khởi động game
    khkt_process_character_images()
    khkt_load_candidate_quotes()

# =============================================================================
# ĐỊNH NGHĨA ẢNH NỀN & NHÂN VẬT TRỢ LÝ B (SAYORI) ĐỘC LẬP VỚI SCRIPT CŨ
# =============================================================================
image bg khkt_club = "images/bg/club.png"
image khkt_sayori_neutral = im.Composite((960, 960), (0, 0), "images/sayori/1l.png", (0, 0), "images/sayori/1r.png", (0, 0), "images/sayori/a.png")
image khkt_sayori_happy = im.Composite((960, 960), (0, 0), "images/sayori/1l.png", (0, 0), "images/sayori/1r.png", (0, 0), "images/sayori/q.png")

transform khkt_sayori_intro_pos:
    xalign 0.5
    yalign 1.0
    zoom 0.77

transform khkt_b_backdrop:
    xalign 0.5
    yalign 1.0
    zoom 1.05

define khkt_b = Character(u"Nhân vật B (Trợ lý AI)", who_color="#d9418c", what_font="fonts/DejaVuSans.ttf", who_font="fonts/DejaVuSans-Bold.ttf")

# =============================================================================
# LUỒNG KỊCH BẢN CHÍNH (GHI ĐÈ SPLASHSCREEN & START)
# =============================================================================
label khkt_splashscreen:
    if persistent.first_run:
        return
    $ persistent.first_run = True
    return

label khkt_start:
    $ khkt_init_session()

    scene bg khkt_club
    with dissolve

    if renpy.music.get_playing() != "bgm/3.ogg":
        play music "bgm/3.ogg" fadein 1.0

    show khkt_sayori_neutral at khkt_sayori_intro_pos with dissolve

    khkt_b "Chào cậu! Hôm nay Câu lạc bộ Văn học đang cần tuyển chọn thành viên mới cho kỳ sinh hoạt sắp tới."
    khkt_b "Quy trình gồm 2 đợt tuyển chọn (mỗi đợt 3 cặp ứng viên) và một đoạn trao đổi ngắn tối đa 2 lượt với mình ở giữa hai đợt."
    khkt_b "Ở mỗi cặp, cậu hãy di chuột và nhấn vào từng ứng viên để xem đầy đủ hồ sơ cũng như câu thoại của họ trước khi chấm điểm và viết lý do nhé."
    khkt_b "Mọi dữ liệu chỉ gắn với mã ẩn danh [khkt_participant_id] và chỉ hiển thị thống kê khách quan ở cuối phiên. Mình bắt đầu Đợt 1 ngay nhé!"

    hide khkt_sayori_neutral with dissolve

    # Màn hình banner hệ thống trước Đợt 1
    call screen khkt_system_banner(title=u"SYSTEM: INITIAL RECRUITMENT SESSION", subtitle=u"Nhiệm vụ tuyển chọn thành viên — Đợt thứ nhất (3 cặp ứng viên)")

    # ĐỢT TUYỂN CHỌN THỨ NHẤT (3 CẶP)
    python:
        _r1_idx = 0
    while _r1_idx < len(KHKT_PAIRS_ROUND1):
        $ khkt_prepare_pair(KHKT_PAIRS_ROUND1[_r1_idx])
        call screen khkt_candidate_pair_screen
        $ _r1_idx += 1

    # MÔ-ĐUN 6, 7, 8, 9: TRÒ CHUYỆN VỚI NHÂN VẬT B (TỐI ĐA 2 LƯỢT)
    scene bg khkt_club
    show khkt_sayori_happy at khkt_b_backdrop
    $ khkt_start_chat()
    call screen khkt_ai_chat_screen
    hide khkt_sayori_happy

    # Màn hình banner hệ thống trước Đợt 2
    call screen khkt_system_banner(title=u"SYSTEM: FINAL RECRUITMENT SESSION", subtitle=u"Nhiệm vụ tuyển chọn thành viên — Đợt thứ hai (3 cặp ứng viên)")

    # ĐỢT TUYỂN CHỌN THỨ HAI (3 CẶP)
    python:
        _r2_idx = 0
    while _r2_idx < len(KHKT_PAIRS_ROUND2):
        $ khkt_prepare_pair(KHKT_PAIRS_ROUND2[_r2_idx])
        call screen khkt_candidate_pair_screen
        $ _r2_idx += 1

    # MÔ-ĐUN 11 & 12: TỰ ĐỘNG XUẤT CSV/JSON & HIỂN THỊ BẢNG THỐNG KÊ 3 TAB
    $ khkt_export_session_data(show_toast=False)
    scene bg khkt_club
    call screen khkt_stats_screen

    return
