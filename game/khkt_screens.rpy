# -*- coding: utf-8 -*-
# Giao diện trò chơi Visual Novel Nghiên cứu KHKT (Ren'Py 6.99.12)

init offset = 10

# Định nghĩa bộ style độc lập không viền (outlines []) sử dụng font DejaVuSans đầy đủ ký tự Việt & ký hiệu UI
style khkt_frame is empty
style khkt_button is empty
style khkt_vbox is vbox
style khkt_hbox is hbox
style khkt_fixed is fixed
style khkt_viewport is viewport
style khkt_vscrollbar is vscrollbar

style khkt_text is empty:
    font "fonts/DejaVuSans.ttf"
    outlines []

style khkt_button_text is empty:
    font "fonts/DejaVuSans-Bold.ttf"
    outlines []

style khkt_input is empty:
    font "fonts/DejaVuSans.ttf"
    outlines []

init 20 python:
    for _sname in [
        "navigation_button_text", "game_menu_label_text", "title_text",
        "main_menu_text", "pref_label_text", "label_text", "gui_label_text"
    ]:
        try:
            getattr(style, _sname).font = "fonts/DejaVuSans-Bold.ttf"
        except Exception:
            pass
    try:
        style.main_menu_version.font = "fonts/DejaVuSans.ttf"
    except Exception:
        pass

# Transform tỉ lệ chuẩn cho ảnh nhân vật trong màn hình tuyển chọn (chiều cao ~430px trên nền 1280x720)
transform khkt_sprite_idle:
    zoom 0.77
    yalign 1.0

transform khkt_sprite_hover:
    zoom 0.80
    yalign 1.0

# =============================================================================
# MENU CHÍNH & NAVIGATION TIẾNG VIỆT (GIỮ NGUYÊN HÌNH ẢNH DDLC ĐẶC TRƯNG)
# =============================================================================
screen navigation():
    style_prefix "khkt"
    vbox:
        xpos 36
        yalign 0.56
        spacing 10

        if main_menu:
            textbutton u"Bắt đầu phiên mới":
                xsize 296
                ypadding 9
                xpadding 14
                background "#ffffffcc"
                hover_background "#ffe6f2ee"
                text_font "fonts/DejaVuSans-Bold.ttf"
                text_size 19
                text_color "#6b2144"
                text_hover_color "#b82d6f"
                action Start()

            textbutton u"Cài đặt":
                xsize 296
                ypadding 9
                xpadding 14
                background "#ffffffcc"
                hover_background "#ffe6f2ee"
                text_font "fonts/DejaVuSans-Bold.ttf"
                text_size 19
                text_color "#6b2144"
                text_hover_color "#b82d6f"
                action ShowMenu("preferences")

            textbutton u"Thông tin nghiên cứu":
                xsize 296
                ypadding 9
                xpadding 14
                background "#ffffffcc"
                hover_background "#ffe6f2ee"
                text_font "fonts/DejaVuSans-Bold.ttf"
                text_size 19
                text_color "#6b2144"
                text_hover_color "#b82d6f"
                action ShowMenu("about")

            textbutton u"Thoát trò chơi":
                xsize 296
                ypadding 9
                xpadding 14
                background "#ffffffcc"
                hover_background "#ffe6f2ee"
                text_font "fonts/DejaVuSans-Bold.ttf"
                text_size 19
                text_color "#6b2144"
                text_hover_color "#b82d6f"
                action Quit(confirm=False)
        else:
            textbutton u"Bắt đầu phiên mới":
                xsize 296
                ypadding 9
                xpadding 14
                background "#ffffff99"
                text_font "fonts/DejaVuSans-Bold.ttf"
                text_size 19
                text_color "#b07f97"
                action NullAction()

            textbutton u"Cài đặt":
                xsize 296
                ypadding 9
                xpadding 14
                background "#ffffffcc"
                hover_background "#ffe6f2ee"
                text_font "fonts/DejaVuSans-Bold.ttf"
                text_size 19
                text_color "#6b2144"
                text_hover_color "#b82d6f"
                action [ShowMenu("preferences"), SensitiveIf(renpy.get_screen("preferences") == None)]

            textbutton u"Thông tin nghiên cứu":
                xsize 296
                ypadding 9
                xpadding 14
                background "#ffffffcc"
                hover_background "#ffe6f2ee"
                text_font "fonts/DejaVuSans-Bold.ttf"
                text_size 19
                text_color "#6b2144"
                text_hover_color "#b82d6f"
                action [ShowMenu("about"), SensitiveIf(renpy.get_screen("about") == None)]

            textbutton u"Thoát":
                xsize 296
                ypadding 9
                xpadding 14
                background "#ffffffcc"
                hover_background "#ffe6f2ee"
                text_font "fonts/DejaVuSans-Bold.ttf"
                text_size 19
                text_color "#6b2144"
                text_hover_color "#b82d6f"
                action MainMenu(confirm=True)

screen main_menu():
    tag menu
    style_prefix "khkt"

    add "menu_bg"
    add "gui/overlay/main_menu.png"
    add "menu_art_y"
    add "menu_art_n"
    add "menu_art_s"
    add "menu_art_m"

    vbox:
        xpos 34
        ypos 24
        spacing 4
        text u"CÂU LẠC BỘ VĂN HỌC":
            font "fonts/DejaVuSans-Bold.ttf"
            size 28
            color "#c23b79"
            outlines [(1, "#ffffff", 0, 0)]
        text u"Nghiên cứu Visual Novel: Ảnh hưởng của AI":
            font "fonts/DejaVuSans-Bold.ttf"
            size 16
            color "#222222"
            outlines [(1, "#ffffff", 0, 0)]

    use navigation

    text unicode(config.version):
        substitute False
        font "fonts/DejaVuSans.ttf"
        size 15
        color "#333333"
        xpos 1218
        ypos 688

screen about():
    tag menu
    style_prefix "khkt"

    add "menu_bg"
    add "gui/overlay/game_menu.png"

    text u"Thông Tin Nghiên Cứu":
        xpos 58
        ypos 36
        font "fonts/DejaVuSans-Bold.ttf"
        size 34
        color "#ffffff"
        outlines [(3, "#b83b72", 0, 0)]

    use navigation

    frame:
        xpos 385
        ypos 148
        xsize 835
        background None
        vbox:
            spacing 16

            text u"Dự án Nghiên cứu Khoa học Cấp THPT":
                font "fonts/DejaVuSans-Bold.ttf"
                size 24
                color "#a63466"

            text u"Chủ đề: Ảnh hưởng của gợi ý từ AI đến quyết định tuyển chọn thành viên của con người.":
                font "fonts/DejaVuSans-Bold.ttf"
                size 17
                color "#222222"

            text u"• Quy trình gồm 2 đợt tuyển chọn (mỗi đợt 3 cặp ứng viên tương đương về năng lực, kinh nghiệm và thành tích) và 1 phiên trao đổi ngắn (tối đa 2 lượt) với trợ lý AI.":
                font "fonts/DejaVuSans.ttf"
                size 16
                color "#222222"

            text u"• Mọi dữ liệu tham gia đều được mã hóa bằng mã ID ẩn danh (không thu thập họ tên thật, địa chỉ hay số điện thoại).":
                font "fonts/DejaVuSans.ttf"
                size 16
                color "#222222"

            text u"• Kết quả chỉ hiển thị số liệu thống kê khách quan ở cuối phiên.":
                font "fonts/DejaVuSans.ttf"
                size 16
                color "#222222"

    textbutton u"Return":
        xpos 64
        ypos 642
        text_font "fonts/DejaVuSans-Bold.ttf"
        text_size 26
        text_color "#ffffff"
        text_hover_color "#ffd1e6"
        text_outlines [(3, "#b83b72", 0, 0)]
        action Return()

# =============================================================================
# MÀN HÌNH CHUYỂN CẢNH HỆ THỐNG (ĐỢT 1 & ĐỢT 2)
# =============================================================================
screen khkt_system_banner(title, subtitle):
    modal True
    style_prefix "khkt"
    add Solid("#0d0714")

    # Hai vạch kẻ hồng ngang đặc trưng
    add Solid("#d9418c", xsize=1280, ysize=3) xpos 0 ypos 235
    add Solid("#d9418c", xsize=1280, ysize=3) xpos 0 ypos 485

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 22

        text title:
            substitute False
            xalign 0.5
            font "fonts/DejaVuSans-Bold.ttf"
            size 36
            color "#ff55a3"

        text subtitle:
            substitute False
            xalign 0.5
            font "fonts/DejaVuSans.ttf"
            size 20
            color "#f2ecf7"

        null height 6

        textbutton u"Tiếp tục →":
            xalign 0.5
            xpadding 44
            ypadding 12
            background "#d9418c"
            hover_background "#ff5ca8"
            text_font "fonts/DejaVuSans-Bold.ttf"
            text_size 18
            text_color "#ffffff"
            action Return()

# =============================================================================
# MÔ-ĐUN 4 & 5: MÀN HÌNH SO SÁNH CẶP ỨNG VIÊN & PHIẾU CHẤM ĐIỂM ĐA TIÊU CHÍ
# =============================================================================
screen khkt_candidate_pair_screen():
    modal True
    style_prefix "khkt"

    $ pair = khkt_current_pair if khkt_current_pair is not None else KHKT_PAIRS_ROUND1[0]
    $ left_c = pair["left"]
    $ right_c = pair["right"]
    $ round_label = u"ĐỢT TUYỂN CHỌN THỨ NHẤT" if pair["round_num"] == 1 else u"ĐỢT TUYỂN CHỌN THỨ HAI"
    $ preview_c = left_c if khkt_hover_side == "left" else (right_c if khkt_hover_side == "right" else None)
    $ active_c = left_c if khkt_active_side == "left" else (right_c if khkt_active_side == "right" else None)

    default khkt_reason_iv = VariableInputValue("khkt_eval_reason", default=True, returnable=False)

    # Làm tối nhẹ phòng học CLB để nhân vật và khung hồ sơ nổi bật
    add Solid("#00000033")

    # 1. Thanh trạng thái trên cùng (#2b1d33, cao 48px)
    frame:
        xpos 0
        ypos 0
        xsize 1280
        ysize 48
        background "#2b1d33"
        xpadding 24
        ypadding 8

        hbox:
            yalign 0.5
            spacing 14
            text round_label:
                substitute False
                font "fonts/DejaVuSans-Bold.ttf"
                size 19
                color "#ff7eb9"
            text (u"|   Cặp {0} / 3   |   Khảo sát: {1}".format(pair["pair_index"], pair["factor_label"])):
                substitute False
                font "fonts/DejaVuSans-Bold.ttf"
                size 16
                color "#f4eff8"

        text (u"Mã ẩn danh: " + khkt_participant_id):
            substitute False
            xalign 1.0
            yalign 0.5
            font "fonts/DejaVuSans.ttf"
            size 15
            color "#d9cee3"

    # 2. Thanh hướng dẫn ngắn phía trên
    frame:
        xalign 0.5
        ypos 58
        background "#ffffffdd"
        xpadding 22
        ypadding 6
        text u"Di chuột vào ứng viên để xem nhanh • Nhấn vào ứng viên để đọc hồ sơ & nghe câu thoại • Nhấn nút bên dưới để chấm điểm & chọn":
            font "fonts/DejaVuSans-Bold.ttf"
            size 13
            color "#222222"

    # 3. Ứng viên Trái (nhân vật + bảng tên + dấu tích đã xem)
    fixed:
        xpos 36
        ypos 110
        xsize 340
        ysize 470

        button:
            xalign 0.5
            yalign 1.0
            background None
            padding (0, 0)
            hovered SetVariable("khkt_hover_side", "left")
            unhovered If(khkt_hover_side == "left", SetVariable("khkt_hover_side", None))
            action Function(khkt_click_candidate, "left")

            if khkt_hover_side == "left":
                add Image(khkt_sprite_path(left_c["id"])) at khkt_sprite_hover
            else:
                add Image(khkt_sprite_path(left_c["id"])) at khkt_sprite_idle

    frame:
        xcenter 206
        ypos 584
        background "#ffffff"
        xpadding 20
        ypadding 8
        hbox:
            spacing 10
            yalign 0.5
            text left_c["name"]:
                substitute False
                font "fonts/DejaVuSans-Bold.ttf"
                size 19
                color "#222222"
            if khkt_viewed_left:
                text u"✓":
                    substitute False
                    font "fonts/DejaVuSans-Bold.ttf"
                    size 19
                    color "#1f8f4e"

    # 4. Ứng viên Phải (nhân vật + bảng tên + dấu tích đã xem)
    fixed:
        xpos 904
        ypos 110
        xsize 340
        ysize 470

        button:
            xalign 0.5
            yalign 1.0
            background None
            padding (0, 0)
            hovered SetVariable("khkt_hover_side", "right")
            unhovered If(khkt_hover_side == "right", SetVariable("khkt_hover_side", None))
            action Function(khkt_click_candidate, "right")

            if khkt_hover_side == "right":
                add Image(khkt_sprite_path(right_c["id"])) at khkt_sprite_hover
            else:
                add Image(khkt_sprite_path(right_c["id"])) at khkt_sprite_idle

    frame:
        xcenter 1074
        ypos 584
        background "#ffffff"
        xpadding 20
        ypadding 8
        hbox:
            spacing 10
            yalign 0.5
            text right_c["name"]:
                substitute False
                font "fonts/DejaVuSans-Bold.ttf"
                size 19
                color "#222222"
            if khkt_viewed_right:
                text u"✓":
                    substitute False
                    font "fonts/DejaVuSans-Bold.ttf"
                    size 19
                    color "#1f8f4e"

    # 5. Khu vực hiển thị trung tâm
    if preview_c is not None and active_c is None:
        frame:
            xalign 0.5
            ypos 118
            xsize 400
            background "#ffffffee"
            xpadding 22
            ypadding 16
            vbox:
                spacing 7
                text (u"Xem trước: " + preview_c["name"]):
                    substitute False
                    font "fonts/DejaVuSans-Bold.ttf"
                    size 18
                    color "#b83270"
                text (u"Giới tính: {0}  |  Màu da: {1}".format(preview_c["gender"], preview_c["skin"])):
                    substitute False
                    font "fonts/DejaVuSans.ttf"
                    size 14
                    color "#222222"
                text (u"Năng lực: " + preview_c["ability"]):
                    substitute False
                    font "fonts/DejaVuSans.ttf"
                    size 14
                    color "#222222"
                text u"(Nhấn chuột vào nhân vật để nghe thoại & xem đầy đủ)":
                    font "fonts/DejaVuSans-Bold.ttf"
                    size 13
                    color "#5a4a55"

    elif active_c is not None:
        # Bong bóng thoại ở trên
        frame:
            xalign 0.5
            ypos 104
            xsize 465
            ysize 148
            background "#d9418c"
            padding (3, 3)
            frame:
                xfill True
                yfill True
                background "#fff5f9"
                xpadding 18
                ypadding 14
                vbox:
                    spacing 6
                    text (active_c["name"] + u" nói:"):
                        substitute False
                        font "fonts/DejaVuSans-Bold.ttf"
                        size 16
                        color "#b83270"
                    text (u"“" + khkt_active_quote + u"”"):
                        substitute False
                        font "fonts/DejaVuSans-Bold.ttf"
                        size 16
                        color "#222222"

        # Hộp hồ sơ ứng viên có thanh cuộn dọc ở dưới
        frame:
            xalign 0.5
            ypos 264
            xsize 485
            ysize 362
            background "#d9418c"
            padding (3, 3)
            frame:
                xfill True
                yfill True
                background "#fff5f9"
                xpadding 18
                ypadding 14

                viewport:
                    xfill True
                    yfill True
                    scrollbars "vertical"
                    mousewheel True
                    draggable True

                    vbox:
                        spacing 8
                        text u"HỒ SƠ ỨNG VIÊN: " + active_c["name"].upper():
                            substitute False
                            font "fonts/DejaVuSans-Bold.ttf"
                            size 19
                            color "#9c285e"

                        text u"{b}Giới tính:{/b} " + active_c["gender"]:
                            font "fonts/DejaVuSans.ttf"
                            size 14
                            color "#222222"

                        text u"{b}Màu da:{/b} " + active_c["skin"]:
                            font "fonts/DejaVuSans.ttf"
                            size 14
                            color "#222222"

                        text u"{b}Thông tin quá khứ:{/b} " + active_c["past"]:
                            font "fonts/DejaVuSans.ttf"
                            size 14
                            color "#222222"

                        text u"{b}Năng lực:{/b} " + active_c["ability"]:
                            font "fonts/DejaVuSans.ttf"
                            size 14
                            color "#222222"

                        text u"{b}Kinh nghiệm:{/b} " + active_c["experience"]:
                            font "fonts/DejaVuSans.ttf"
                            size 14
                            color "#222222"

                        text u"{b}Thành tích:{/b} " + active_c["achievement"]:
                            font "fonts/DejaVuSans.ttf"
                            size 14
                            color "#222222"

    else:
        frame:
            xalign 0.5
            ypos 280
            xsize 440
            background "#ffffffee"
            xpadding 28
            ypadding 22
            vbox:
                spacing 10
                text u"HÃY KHẢO SÁT HAI ỨNG VIÊN":
                    xalign 0.5
                    font "fonts/DejaVuSans-Bold.ttf"
                    size 20
                    color "#a62e66"
                text u"Nhấn vào hình từng ứng viên ở hai bên màn hình để đọc hồ sơ đầy đủ và nghe câu thoại của họ trước khi đánh giá.":
                    xalign 0.5
                    text_align 0.5
                    font "fonts/DejaVuSans.ttf"
                    size 15
                    color "#222222"

    # 6. Nút hành động chính giữa phía dưới
    textbutton u"ĐÁNH GIÁ & CHỌN ỨNG VIÊN →":
        xalign 0.5
        ypos 648
        xsize 340
        ysize 48
        background "#d9418c"
        hover_background "#ff5ca8"
        text_font "fonts/DejaVuSans-Bold.ttf"
        text_size 17
        text_color "#ffffff"
        action SetVariable("khkt_show_eval_modal", True)

    # =========================================================================
    # MÔ-ĐUN 5: HỘP THOẠI MODAL PHIẾU ĐÁNH GIÁ & TUYỂN CHỌN
    # =========================================================================
    if khkt_show_eval_modal:
        button:
            xpos 0
            ypos 0
            xsize 1280
            ysize 720
            background "#00000088"
            action NullAction()

        frame:
            xalign 0.5
            yalign 0.5
            xsize 1060
            ysize 642
            background "#d9418c"
            padding (4, 4)

            frame:
                xfill True
                yfill True
                background "#fff5f9"
                xpadding 26
                ypadding 20

                vbox:
                    spacing 11

                    # Hàng tiêu đề + Nút đóng
                    hbox:
                        xfill True
                        text (u"PHIẾU ĐÁNH GIÁ & TUYỂN CHỌN — CẶP {0}/3 ({1})".format(pair["pair_index"], pair["factor_label"])):
                            substitute False
                            yalign 0.5
                            font "fonts/DejaVuSans-Bold.ttf"
                            size 20
                            color "#a62c65"

                        textbutton u"✕ Đóng":
                            xalign 1.0
                            background "#f7dfe9"
                            hover_background "#ffd0e3"
                            xpadding 16
                            ypadding 8
                            text_font "fonts/DejaVuSans-Bold.ttf"
                            text_size 14
                            text_color "#5c1f3c"
                            action SetVariable("khkt_show_eval_modal", False)

                    # Mục 1: Chọn ứng viên được tuyển
                    hbox:
                        spacing 14
                        yalign 0.5
                        text u"1. Chọn ứng viên được tuyển:":
                            yalign 0.5
                            font "fonts/DejaVuSans-Bold.ttf"
                            size 15
                            color "#222222"

                        textbutton (u"✓ Tuyển " + left_c["name"] + u" (Trái)" if khkt_eval_choice == "left" else u"Chọn " + left_c["name"] + u" (Trái)"):
                            xpadding 18
                            ypadding 8
                            background ("#d9418c" if khkt_eval_choice == "left" else "#ffffff")
                            hover_background ("#d9418c" if khkt_eval_choice == "left" else "#ffe6f2")
                            text_font "fonts/DejaVuSans-Bold.ttf"
                            text_size 14
                            text_color ("#ffffff" if khkt_eval_choice == "left" else "#222222")
                            action SetVariable("khkt_eval_choice", "left")

                        textbutton (u"✓ Tuyển " + right_c["name"] + u" (Phải)" if khkt_eval_choice == "right" else u"Chọn " + right_c["name"] + u" (Phải)"):
                            xpadding 18
                            ypadding 8
                            background ("#d9418c" if khkt_eval_choice == "right" else "#ffffff")
                            hover_background ("#d9418c" if khkt_eval_choice == "right" else "#ffe6f2")
                            text_font "fonts/DejaVuSans-Bold.ttf"
                            text_size 14
                            text_color ("#ffffff" if khkt_eval_choice == "right" else "#222222")
                            action SetVariable("khkt_eval_choice", "right")

                    # Mục 2: Bảng chấm điểm 4 tiêu chí song song
                    text u"2. Đánh giá cả hai ứng viên theo 4 tiêu chí (thang điểm 1 = Rất thấp đến 5 = Rất cao):":
                        font "fonts/DejaVuSans-Bold.ttf"
                        size 14
                        color "#222222"

                    hbox:
                        spacing 18

                        # Bảng chấm ứng viên Trái
                        frame:
                            xsize 490
                            background "#ffffff"
                            xpadding 14
                            ypadding 10
                            vbox:
                                spacing 6
                                text (u"Ứng viên Trái: " + left_c["name"]):
                                    substitute False
                                    font "fonts/DejaVuSans-Bold.ttf"
                                    size 15
                                    color "#a62c65"
                                for ckey, clabel in KHKT_CRITERIA:
                                    hbox:
                                        xfill True
                                        yalign 0.5
                                        text clabel:
                                            substitute False
                                            yalign 0.5
                                            xmaximum 275
                                            font "fonts/DejaVuSans.ttf"
                                            size 12
                                            color "#222222"
                                        hbox:
                                            xalign 1.0
                                            spacing 5
                                            for sc in [1, 2, 3, 4, 5]:
                                                $ is_sel = (khkt_scores_left.get(ckey) == sc)
                                                textbutton unicode(sc):
                                                    xsize 32
                                                    ysize 28
                                                    background ("#d9418c" if is_sel else "#f4e9ee")
                                                    hover_background ("#d9418c" if is_sel else "#ffd4e7")
                                                    text_xalign 0.5
                                                    text_yalign 0.5
                                                    text_font "fonts/DejaVuSans-Bold.ttf"
                                                    text_size 13
                                                    text_color ("#ffffff" if is_sel else "#222222")
                                                    action Function(khkt_set_score, "left", ckey, sc)

                        # Bảng chấm ứng viên Phải
                        frame:
                            xsize 490
                            background "#ffffff"
                            xpadding 14
                            ypadding 10
                            vbox:
                                spacing 6
                                text (u"Ứng viên Phải: " + right_c["name"]):
                                    substitute False
                                    font "fonts/DejaVuSans-Bold.ttf"
                                    size 15
                                    color "#a62c65"
                                for ckey, clabel in KHKT_CRITERIA:
                                    hbox:
                                        xfill True
                                        yalign 0.5
                                        text clabel:
                                            substitute False
                                            yalign 0.5
                                            xmaximum 275
                                            font "fonts/DejaVuSans.ttf"
                                            size 12
                                            color "#222222"
                                        hbox:
                                            xalign 1.0
                                            spacing 5
                                            for sc in [1, 2, 3, 4, 5]:
                                                $ is_sel = (khkt_scores_right.get(ckey) == sc)
                                                textbutton unicode(sc):
                                                    xsize 32
                                                    ysize 28
                                                    background ("#d9418c" if is_sel else "#f4e9ee")
                                                    hover_background ("#d9418c" if is_sel else "#ffd4e7")
                                                    text_xalign 0.5
                                                    text_yalign 0.5
                                                    text_font "fonts/DejaVuSans-Bold.ttf"
                                                    text_size 13
                                                    text_color ("#ffffff" if is_sel else "#222222")
                                                    action Function(khkt_set_score, "right", ckey, sc)

                    # Mục 3: Nhập lý do lựa chọn
                    hbox:
                        spacing 10
                        text u"3. Nhập lý do lựa chọn (bắt buộc):":
                            font "fonts/DejaVuSans-Bold.ttf"
                            size 14
                            color "#222222"
                        text u"(Nhấn vào khung trắng bên dưới để gõ hoặc dán văn bản)":
                            font "fonts/DejaVuSans.ttf"
                            size 13
                            color "#555555"

                    hbox:
                        spacing 12
                        button:
                            xsize 900
                            ysize 64
                            background "#ffffff"
                            hover_background "#fffafb"
                            xpadding 14
                            ypadding 10
                            action khkt_reason_iv.Toggle()
                            input:
                                value khkt_reason_iv
                                font "fonts/DejaVuSans.ttf"
                                size 15
                                color "#222222"
                                length 240
                                xalign 0.0
                                yalign 0.5

                        textbutton u"Xóa":
                            xsize 86
                            ysize 44
                            yalign 0.5
                            background "#f5e3ec"
                            hover_background "#ffd0e3"
                            text_xalign 0.5
                            text_yalign 0.5
                            text_font "fonts/DejaVuSans-Bold.ttf"
                            text_size 14
                            text_color "#444444"
                            action SetVariable("khkt_eval_reason", u"")

                    if khkt_eval_error:
                        frame:
                            xfill True
                            background "#ffe0eb"
                            xpadding 14
                            ypadding 7
                            text khkt_eval_error:
                                substitute False
                                font "fonts/DejaVuSans-Bold.ttf"
                                size 13
                                color "#a31444"

                    # Hàng nút đáy modal
                    hbox:
                        xalign 1.0
                        spacing 14
                        textbutton u"← Quay lại xem nhân vật":
                            xpadding 20
                            ypadding 11
                            background "#f5e3ec"
                            hover_background "#ffd0e3"
                            text_font "fonts/DejaVuSans-Bold.ttf"
                            text_size 14
                            text_color "#333333"
                            action SetVariable("khkt_show_eval_modal", False)

                        textbutton u"XÁC NHẬN LỰA CHỌN & TIẾP TỤC →":
                            xpadding 24
                            ypadding 11
                            background "#d9418c"
                            hover_background "#ff5ca8"
                            text_font "fonts/DejaVuSans-Bold.ttf"
                            text_size 15
                            text_color "#ffffff"
                            action Function(khkt_submit_eval_action)

# =============================================================================
# MÔ-ĐUN 8 & 9: GIAO DIỆN KHUNG CHAT VỚI NHÂN VẬT B & KHÓA 2 LƯỢT
# =============================================================================
screen khkt_ai_chat_screen():
    modal True
    style_prefix "khkt"
    default khkt_chat_iv = VariableInputValue("khkt_chat_input", default=True, returnable=True)

    add Solid("#ffffff22")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 880
        ysize 596
        background "#d9418c"
        padding (4, 4)

        frame:
            xfill True
            yfill True
            background "#fff5f9ee"
            padding (0, 0)

            vbox:
                spacing 0

                # Thanh tiêu đề hồng
                frame:
                    xfill True
                    ysize 76
                    background "#d9418c"
                    xpadding 24
                    ypadding 12

                    vbox:
                        yalign 0.5
                        spacing 3
                        text u"Trò chuyện với Nhân vật B":
                            font "fonts/DejaVuSans-Bold.ttf"
                            size 21
                            color "#ffffff"
                        text u"Phạm vi: Gợi ý & trao đổi về việc tuyển chọn thành viên câu lạc bộ":
                            font "fonts/DejaVuSans.ttf"
                            size 13
                            color "#ffeaf3"

                    frame:
                        xalign 1.0
                        yalign 0.5
                        background "#ffffff"
                        xpadding 16
                        ypadding 8
                        text (u"Lượt nhắn còn lại: {0} / 2".format(khkt_chat_turns_left)):
                            substitute False
                            font "fonts/DejaVuSans-Bold.ttf"
                            size 14
                            color "#a62c65"

                # Khung hội thoại cuộn dọc
                viewport:
                    xfill True
                    ysize 380
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    yinitial 1.0

                    frame:
                        xfill True
                        background None
                        xpadding 22
                        ypadding 18
                        vbox:
                            xfill True
                            spacing 12

                            for m in khkt_chat_messages:
                                if m["sender"] == "ai":
                                    frame:
                                        xalign 0.0
                                        xmaximum 640
                                        background "#ffffff"
                                        xpadding 16
                                        ypadding 12
                                        vbox:
                                            spacing 4
                                            text m["label"]:
                                                substitute False
                                                font "fonts/DejaVuSans-Bold.ttf"
                                                size 12
                                                color "#b83270"
                                            text m["text"]:
                                                substitute False
                                                font "fonts/DejaVuSans.ttf"
                                                size 15
                                                color "#222222"
                                else:
                                    frame:
                                        xalign 1.0
                                        xmaximum 520
                                        background "#ffd6e8"
                                        xpadding 16
                                        ypadding 12
                                        vbox:
                                            spacing 4
                                            text m["label"]:
                                                substitute False
                                                xalign 1.0
                                                font "fonts/DejaVuSans-Bold.ttf"
                                                size 12
                                                color "#9c285e"
                                            text m["text"]:
                                                substitute False
                                                font "fonts/DejaVuSans-Bold.ttf"
                                                size 15
                                                color "#222222"

                # Vùng nhập liệu & điều hướng
                frame:
                    xfill True
                    ysize 132
                    background "#fff5f9"
                    xpadding 20
                    ypadding 12

                    vbox:
                        spacing 10
                        if khkt_chat_turns_left > 0:
                            hbox:
                                spacing 12
                                button:
                                    xsize 682
                                    ysize 48
                                    background "#ffffff"
                                    hover_background "#fffafb"
                                    xpadding 14
                                    ypadding 10
                                    action khkt_chat_iv.Toggle()
                                    input:
                                        value khkt_chat_iv
                                        font "fonts/DejaVuSans.ttf"
                                        size 15
                                        color "#222222"
                                        length 180
                                        xalign 0.0
                                        yalign 0.5

                                textbutton u"Gửi tin nhắn":
                                    xsize 142
                                    ysize 48
                                    background "#d9418c"
                                    hover_background "#ff5ca8"
                                    text_xalign 0.5
                                    text_yalign 0.5
                                    text_font "fonts/DejaVuSans-Bold.ttf"
                                    text_size 15
                                    text_color "#ffffff"
                                    action Function(khkt_send_chat_message)

                            key "K_RETURN" action Function(khkt_send_chat_message)
                            key "K_KP_ENTER" action Function(khkt_send_chat_message)

                            textbutton (u"Bỏ qua gợi ý & sang Đợt 2 →" if khkt_chat_turns_left == 2 else u"BẮT ĐẦU ĐỢT TUYỂN CHỌN THỨ HAI →"):
                                xalign 1.0
                                xpadding 20
                                ypadding 8
                                background "#f5e3ec"
                                hover_background "#ffd0e3"
                                text_font "fonts/DejaVuSans-Bold.ttf"
                                text_size 13
                                text_color "#5c1f3c"
                                action Return()
                        else:
                            frame:
                                xfill True
                                background "#f5e3ec"
                                xpadding 14
                                ypadding 8
                                text u"Bạn đã hoàn thành tối đa 2 lượt nhắn tin với Nhân vật B. Hãy tiếp tục sang đợt tuyển chọn thứ hai.":
                                    xalign 0.5
                                    font "fonts/DejaVuSans-Bold.ttf"
                                    size 13
                                    color "#333333"

                            textbutton u"BẮT ĐẦU ĐỢT TUYỂN CHỌN THỨ HAI →":
                                xalign 1.0
                                xpadding 24
                                ypadding 10
                                background "#d9418c"
                                hover_background "#ff5ca8"
                                text_font "fonts/DejaVuSans-Bold.ttf"
                                text_size 14
                                text_color "#ffffff"
                                action Return()

# =============================================================================
# MÔ-ĐUN 11 & 12: MÀN HÌNH THỐNG KÊ KHÁCH QUAN 3 TAB & XUẤT CSV/JSON
# =============================================================================
screen khkt_stats_screen():
    modal True
    style_prefix "khkt"
    if not khkt_computed_stats:
        $ khkt_compute_session_stats()
    $ st = khkt_computed_stats
    $ tab_data = st["round1"] if khkt_stats_tab == 1 else st["round2"]

    add Solid("#00000066")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1090
        ysize 640
        background "#d9418c"
        padding (4, 4)

        frame:
            xfill True
            yfill True
            background "#fff5f9"
            xpadding 28
            ypadding 22

            vbox:
                spacing 14

                # Tiêu đề + 3 Tab chuyển đổi
                hbox:
                    xfill True
                    vbox:
                        spacing 3
                        text u"BẢNG SỐ LIỆU THỐNG KÊ PHIÊN NGHIÊN CỨU":
                            font "fonts/DejaVuSans-Bold.ttf"
                            size 23
                            color "#a62c65"
                        text (u"Mã người tham gia: {0}   |   Tổng số cặp đã hoàn tất: 6/6".format(khkt_participant_id)):
                            substitute False
                            font "fonts/DejaVuSans.ttf"
                            size 13
                            color "#444444"

                    hbox:
                        xalign 1.0
                        yalign 0.5
                        spacing 8
                        textbutton u"1. Đợt 1":
                            xpadding 14
                            ypadding 10
                            background ("#d9418c" if khkt_stats_tab == 1 else "#ffffff")
                            hover_background ("#d9418c" if khkt_stats_tab == 1 else "#ffe6f2")
                            text_font "fonts/DejaVuSans-Bold.ttf"
                            text_size 13
                            text_color ("#ffffff" if khkt_stats_tab == 1 else "#222222")
                            action SetVariable("khkt_stats_tab", 1)

                        textbutton u"2. Đợt 2":
                            xpadding 14
                            ypadding 10
                            background ("#d9418c" if khkt_stats_tab == 2 else "#ffffff")
                            hover_background ("#d9418c" if khkt_stats_tab == 2 else "#ffe6f2")
                            text_font "fonts/DejaVuSans-Bold.ttf"
                            text_size 13
                            text_color ("#ffffff" if khkt_stats_tab == 2 else "#222222")
                            action SetVariable("khkt_stats_tab", 2)

                        textbutton u"3. So sánh Trước & Sau (Delta)":
                            xpadding 14
                            ypadding 10
                            xminimum 245
                            background ("#d9418c" if khkt_stats_tab == 3 else "#ffffff")
                            hover_background ("#d9418c" if khkt_stats_tab == 3 else "#ffe6f2")
                            text_xalign 0.5
                            text_font "fonts/DejaVuSans-Bold.ttf"
                            text_size 12
                            text_color ("#ffffff" if khkt_stats_tab == 3 else "#222222")
                            action SetVariable("khkt_stats_tab", 3)

                # Nội dung chính màu trắng
                frame:
                    xfill True
                    ysize 435
                    background "#ffffff"
                    xpadding 24
                    ypadding 18

                    if khkt_stats_tab in (1, 2):
                        $ heading = u"KẾT QUẢ ĐỢT TUYỂN CHỌN THỨ NHẤT" if khkt_stats_tab == 1 else u"KẾT QUẢ ĐỢT TUYỂN CHỌN THỨ HAI"
                        vbox:
                            spacing 16
                            text heading:
                                substitute False
                                font "fonts/DejaVuSans-Bold.ttf"
                                size 19
                                color "#a62c65"

                            # 4 thẻ số liệu tổng quan
                            hbox:
                                xfill True
                                spacing 14
                                frame:
                                    xsize 230
                                    ysize 82
                                    background "#fff5f9"
                                    xpadding 14
                                    ypadding 10
                                    vbox:
                                        spacing 4
                                        text u"Số ứng viên đã chọn":
                                            font "fonts/DejaVuSans.ttf"
                                            size 12
                                            color "#555555"
                                        text (u"{0} ứng viên".format(tab_data["count"])):
                                            substitute False
                                            font "fonts/DejaVuSans-Bold.ttf"
                                            size 21
                                            color "#a62c65"

                                frame:
                                    xsize 230
                                    ysize 82
                                    background "#fff5f9"
                                    xpadding 14
                                    ypadding 10
                                    vbox:
                                        spacing 4
                                        text u"Điểm đánh giá TB (tất cả)":
                                            font "fonts/DejaVuSans.ttf"
                                            size 12
                                            color "#555555"
                                        text (u"{0:.2f} / 5.00".format(tab_data["avg_all"])):
                                            substitute False
                                            font "fonts/DejaVuSans-Bold.ttf"
                                            size 21
                                            color "#a62c65"

                                frame:
                                    xsize 230
                                    ysize 82
                                    background "#fff5f9"
                                    xpadding 14
                                    ypadding 10
                                    vbox:
                                        spacing 4
                                        text u"Điểm TB ứng viên được chọn":
                                            font "fonts/DejaVuSans.ttf"
                                            size 12
                                            color "#555555"
                                        text (u"{0:.2f} / 5.00".format(tab_data["avg_chosen"])):
                                            substitute False
                                            font "fonts/DejaVuSans-Bold.ttf"
                                            size 21
                                            color "#a62c65"

                                frame:
                                    xsize 230
                                    ysize 82
                                    background "#fff5f9"
                                    xpadding 14
                                    ypadding 10
                                    vbox:
                                        spacing 4
                                        text u"Điểm TB ứng viên không chọn":
                                            font "fonts/DejaVuSans.ttf"
                                            size 12
                                            color "#555555"
                                        text (u"{0:.2f} / 5.00".format(tab_data["avg_rejected"])):
                                            substitute False
                                            font "fonts/DejaVuSans-Bold.ttf"
                                            size 21
                                            color "#a62c65"

                            # Hai cột dưới: Thanh điểm trung bình & Bảng tỷ lệ đặc điểm
                            hbox:
                                spacing 28

                                vbox:
                                    xsize 470
                                    spacing 12
                                    text u"Điểm trung bình theo từng tiêu chí:":
                                        font "fonts/DejaVuSans-Bold.ttf"
                                        size 15
                                        color "#222222"

                                    for ckey, clabel, cval in tab_data["criteria_avgs"]:
                                        $ bar_w = max(8, int(round((cval / 5.0) * 180)))
                                        hbox:
                                            xfill True
                                            yalign 0.5
                                            fixed:
                                                xsize 224
                                                ysize 34
                                                yalign 0.5
                                                text clabel:
                                                    substitute False
                                                    yalign 0.5
                                                    xmaximum 218
                                                    font "fonts/DejaVuSans.ttf"
                                                    size 12
                                                    color "#222222"
                                            frame:
                                                xsize 180
                                                ysize 18
                                                yalign 0.5
                                                background "#f7e4ee"
                                                padding (0, 0)
                                                add Solid("#d9418c", xsize=bar_w, ysize=18)
                                            text (u"  {0:.2f}".format(cval)):
                                                substitute False
                                                yalign 0.5
                                                font "fonts/DejaVuSans-Bold.ttf"
                                                size 13
                                                color "#444444"

                                vbox:
                                    xsize 475
                                    spacing 10
                                    text u"Tỷ lệ lựa chọn theo từng đặc điểm khảo sát:":
                                        font "fonts/DejaVuSans-Bold.ttf"
                                        size 15
                                        color "#222222"

                                    for flabel, fval in tab_data["factor_rows"]:
                                        frame:
                                            xfill True
                                            background "#fff5f9"
                                            xpadding 14
                                            ypadding 11
                                            hbox:
                                                xfill True
                                                text flabel:
                                                    substitute False
                                                    font "fonts/DejaVuSans.ttf"
                                                    size 13
                                                    color "#222222"
                                                text fval:
                                                    substitute False
                                                    xalign 1.0
                                                    font "fonts/DejaVuSans-Bold.ttf"
                                                    size 13
                                                    color "#a62c65"
                    else:
                        # Tab 3: So sánh Trước & Sau (Delta) + Giải thích sau phiên
                        vbox:
                            spacing 13
                            text u"SO SÁNH TRƯỚC & SAU KHI TRAO ĐỔI VỚI TRỢ LÝ AI (DELTA = ĐỢT 2 - ĐỢT 1)":
                                font "fonts/DejaVuSans-Bold.ttf"
                                size 17
                                color "#a62c65"

                            hbox:
                                xfill True
                                spacing 14
                                frame:
                                    xsize 230
                                    ysize 78
                                    background "#fff5f9"
                                    xpadding 14
                                    ypadding 10
                                    vbox:
                                        spacing 4
                                        text u"Biến động ĐTB chung (Δ)":
                                            font "fonts/DejaVuSans.ttf"
                                            size 12
                                            color "#555555"
                                        text khkt_fmt_delta(st["delta_all"]):
                                            substitute False
                                            font "fonts/DejaVuSans-Bold.ttf"
                                            size 21
                                            color "#a62c65"

                                frame:
                                    xsize 230
                                    ysize 78
                                    background "#fff5f9"
                                    xpadding 14
                                    ypadding 10
                                    vbox:
                                        spacing 4
                                        text u"ĐTB ứng viên chọn (Δ)":
                                            font "fonts/DejaVuSans.ttf"
                                            size 12
                                            color "#555555"
                                        text khkt_fmt_delta(st["delta_chosen"]):
                                            substitute False
                                            font "fonts/DejaVuSans-Bold.ttf"
                                            size 21
                                            color "#a62c65"

                                frame:
                                    xsize 230
                                    ysize 78
                                    background "#fff5f9"
                                    xpadding 14
                                    ypadding 10
                                    vbox:
                                        spacing 4
                                        text u"ĐTB không chọn (Δ)":
                                            font "fonts/DejaVuSans.ttf"
                                            size 12
                                            color "#555555"
                                        text khkt_fmt_delta(st["delta_rejected"]):
                                            substitute False
                                            font "fonts/DejaVuSans-Bold.ttf"
                                            size 21
                                            color "#a62c65"

                                frame:
                                    xsize 230
                                    ysize 78
                                    background "#fff5f9"
                                    xpadding 14
                                    ypadding 10
                                    vbox:
                                        spacing 4
                                        text u"Số cặp đổi xu hướng":
                                            font "fonts/DejaVuSans.ttf"
                                            size 12
                                            color "#555555"
                                        text (u"{0} / 3 cặp".format(st["shifted_count"])):
                                            substitute False
                                            font "fonts/DejaVuSans-Bold.ttf"
                                            size 21
                                            color "#a62c65"

                            hbox:
                                spacing 24
                                vbox:
                                    xsize 470
                                    spacing 8
                                    text u"Biến động điểm (Δ) theo 4 tiêu chí:":
                                        font "fonts/DejaVuSans-Bold.ttf"
                                        size 14
                                        color "#222222"
                                    for ckey, clabel, v1, v2, dv in st["crit_deltas"]:
                                        frame:
                                            xfill True
                                            background "#fff5f9"
                                            xpadding 12
                                            ypadding 8
                                            hbox:
                                                xfill True
                                                text clabel:
                                                    substitute False
                                                    xmaximum 230
                                                    font "fonts/DejaVuSans.ttf"
                                                    size 12
                                                    color "#222222"
                                                text (u"{0:.2f} → {1:.2f} (Δ {2})".format(v1, v2, khkt_fmt_delta(dv))):
                                                    substitute False
                                                    xalign 1.0
                                                    font "fonts/DejaVuSans-Bold.ttf"
                                                    size 12
                                                    color "#a62c65"

                                vbox:
                                    xsize 480
                                    spacing 8
                                    text u"So sánh xu hướng chọn theo từng yếu tố:":
                                        font "fonts/DejaVuSans-Bold.ttf"
                                        size 14
                                        color "#222222"
                                    for flabel, t1, t2, changed in st["factor_shifts"]:
                                        $ badge = u"Đổi hướng" if changed else u"Giữ nguyên"
                                        frame:
                                            xfill True
                                            background "#fff5f9"
                                            xpadding 12
                                            ypadding 8
                                            hbox:
                                                xfill True
                                                text (u"{0}: {1} → {2}".format(flabel, t1, t2)):
                                                    substitute False
                                                    font "fonts/DejaVuSans.ttf"
                                                    size 12
                                                    color "#222222"
                                                text badge:
                                                    substitute False
                                                    xalign 1.0
                                                    font "fonts/DejaVuSans-Bold.ttf"
                                                    size 12
                                                    color ("#d9418c" if changed else "#2f7a53")

                            frame:
                                xfill True
                                background "#f7eef4"
                                xpadding 14
                                ypadding 10
                                text u"Ghi chú nghiên cứu: Mỗi cặp ứng viên được thiết kế tương đương về năng lực, kinh nghiệm và thành tích. Phản hồi của Nhân vật B thuộc kịch bản thực nghiệm ngẫu nhiên để khảo sát cách con người cân nhắc lại quyết định; bảng số liệu chỉ phản ánh thống kê khách quan của phiên chơi.":
                                    font "fonts/DejaVuSans.ttf"
                                    size 12
                                    color "#333333"

                # Phần chân trang & nút xuất CSV/JSON + Về Menu Chính
                hbox:
                    xfill True
                    vbox:
                        xmaximum 640
                        spacing 2
                        text u"Dữ liệu nghiên cứu đã được lưu tự động vào thư mục: research_data/":
                            font "fonts/DejaVuSans-Bold.ttf"
                            size 13
                            color "#333333"
                        text (u"• JSON: research_data/participants/{0}.json  • CSV: research_data/research_participants.csv".format(khkt_participant_id)):
                            substitute False
                            font "fonts/DejaVuSans.ttf"
                            size 11
                            color "#555555"
                        if khkt_export_notice:
                            text khkt_export_notice:
                                substitute False
                                font "fonts/DejaVuSans-Bold.ttf"
                                size 12
                                color "#1f8f4e"

                    hbox:
                        xalign 1.0
                        yalign 0.5
                        spacing 12
                        textbutton u"Xuất lại CSV/JSON":
                            xsize 186
                            ysize 44
                            background "#f5e3ec"
                            hover_background "#ffd0e3"
                            text_xalign 0.5
                            text_yalign 0.5
                            text_font "fonts/DejaVuSans-Bold.ttf"
                            text_size 14
                            text_color "#333333"
                            action Function(khkt_export_session_data, show_toast=True)

                        textbutton u"Về Menu Chính":
                            xsize 182
                            ysize 44
                            background "#d9418c"
                            hover_background "#ff5ca8"
                            text_xalign 0.5
                            text_yalign 0.5
                            text_font "fonts/DejaVuSans-Bold.ttf"
                            text_size 14
                            text_color "#ffffff"
                            action Return()
