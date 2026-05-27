playlist = []

while True:
    choice = input("""
==================MENU QUẢN LÝ DANH SÁCH PHÁT=============
1. Thêm bài hát vào danh sách phát
2. Xem danh sách phát
3. Xóa bài hát khỏi danh sách
4. Sắp xếp và trích xuất danh sách
5. Thoát chương trình
==========================================================
Nhập Lựa chọn của bạn: """)
    while not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        choice = input("Nhập lại lựa chọn: ")
    choice = int(choice)

    match choice :
        case 1:
            choice_insert = int(input("""
    ---- THÊM BÀI HÁT ----
    1. Thêm vào cuối danh sách
    2. Chèn vao vị trí cụ thể
    Nhập Lựa chọn: """))
            if choice_insert == 1 :
                insert_playlist = input("Nhập tên bài hát: ")
                playlist.append(insert_playlist)
                print("Thêm bài hát thành công")
                print("Số lượng bài hát trong danh sách: ", len(playlist))
            elif choice_insert == 2 :
                insert_playlist = input("Nhập tên bài hát: ")
                insert_index = int(input("Nhập vị trí cần chèn: "))
                if 1 <= insert_index <= len(playlist) + 1:
                    playlist.insert(insert_index - 1, insert_playlist)
                    print("Thêm bài hát thành công")
                    print("Số lượng bài hát trong danh sách: ", len(playlist))
                else :
                    print("Vị trí không hợp lệ")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        case 2:
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:
                print("--- DANH SÁCH PHÁT ---")
                for index, song in enumerate(playlist):
                    print(f"{index + 1}. {song}")
                print("Tổng số bài hát: ", len(playlist))
        case 3:   
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:
                print("--- DANH SÁCH PHÁT ---")
                for index, song in enumerate(playlist):
                    print(f"{index + 1}. {song}") 
                choice_delete = int(input("""--- XÓA BÀI HÁT ---
            1. Xóa theo bài hát
            2. Xóa theo số thứ tự
            Nhập Lựa chọn: """))
                if choice_delete == 1:
                    delete_playlist = input("Nhập tên bài hát cần xóa: ").strip().lower()
                    for song in playlist:
                        if song.lower() == delete_playlist:
                            playlist.remove(song)
                            print(f"Đã xóa bài hát '{song}' khỏi danh sách.")
                            break
                        else:
                            print("Không tìm thấy bài hát trong danh sách phát")
                elif choice_delete == 2:
                    delete_index = int(input("Nhập vị trí cần xóa: "))
                    if 1 <= delete_index <= len(playlist):
                        playlist.pop(delete_index - 1)
                        print(f"Đã xóa bài hát ở vị trí {delete_index} khỏi danh sách.")
                    else :
                        print("Vị trí không hợp lệ")
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")  
        case 4: 
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:
                print("--- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH ---")
                choice_extract = int(input("""
                1. Sắp xếp danh sách theo bảng chữ cái A - Z
                2. Hiện thị 3 bài hát đầu tiên
                Nhập Lựa chọn: """))
                if choice_extract == 1 :
                    playlist.sort()
                    print("Danh sách phát đã được sắp xếp theo bảng chữ cái A - Z")
                elif choice_extract == 2 :
                    print("3 bài hát đầu tiên trong danh sách phát:")
                    for i in range(3):
                        print(f"{i + 1}. {playlist[i]}")
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

            
                

