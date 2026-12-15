# Phân tích và thiết kế: Xem tiếp FPT Play

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Thông báo bẫy |
|---|---|---|---|
|1. Xem danh sách|Không nhập|In `to_text()` và `Có <n> chương trình`|Danh sách rỗng: `None` và `Có 0 chương trình`|
|2. Mở một chương trình|Tên từ 1 đến 40 ký tự|In `Đang xem: <tên>.`; nếu có thể bỏ tail thì thêm `Đã bỏ chương trình cũ nhất: <tên>.`|Tên rỗng hoặc quá 40 ký tự: `Lỗi: Tên chương trình phải có từ 1 đến 40 ký tự`|
|3. Xem tiếp|Không nhập|In `Tiếp tục xem: <tên đầu>`|Danh sách rỗng: `Danh sách xem tiếp đang rỗng.`|
|4. Đánh dấu đã xem xong|Tên chương trình|In `Đã xem xong <tên>.`|Không có tên: `Lỗi: Không có <tên> trong danh sách xem tiếp`; tên sai định dạng: thông báo tên|
|5. Thoát|Không nhập|In `Hẹn gặp lại trên FPT Play!` và kết thúc|Lựa chọn ngoài 1-5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`|

## 2. Luồng chương trình

Khởi tạo danh sách mẫu bằng `make_list()` với 4 node, head trỏ chương trình gần nhất, tail trỏ chương trình lâu nhất.

1. In menu; đọc lựa chọn.
2. Lựa chọn 1: duyệt từ head và in chuỗi linked-list cùng số node.
3. Lựa chọn 2: bỏ khoảng trắng hai đầu tên, kiểm tra độ dài, nếu đã tồn tại thì xóa node đó, sau đó thêm đầu danh sách. Nếu vượt 5, lưu tail rồi xóa tail.
4. Lựa chọn 3: đọc `head.value` nếu danh sách không rỗng.
5. Lựa chọn 4: kiểm tra tên, tìm và xóa node đầu tiên; nếu không tìm thấy thì báo lỗi.
6. Lựa chọn 5: in lời tạm biệt và thoát.
7. Lựa chọn khác: in thông báo menu sai rồi lặp lại.

## 3. Sơ đồ head, tail


## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
|`add_first`|Danh sách rỗng|`head = tail = None`|Node mới là cả head lẫn tail|
|`add_first`|Danh sách có node|`head=A, tail=Z`|Node mới là head, tail không đổi|
|`remove`|Danh sách rỗng|`head=tail=None`|Trả `False`, cả hai vẫn `None`|
|`remove`|Một node trùng value|`head=tail=A`|Trả `True`; `head=tail=None`|
|`remove`|Trúng head|`head=A -> B -> tail(C)`|A bị gỡ, head=B|
|`remove`|Trúng tail|`A -> B -> tail(C)`|C bị gỡ, tail=B|
|`remove`|Node ở giữa|`A -> B -> C`|Nút trước B trỏ thẳng C|
|`remove`|Không tìm thấy|Danh sách không đổi|Trả `False`|

## 5. Big-O

| Phương pháp | Big-O |
|---|---|
|`add_first`, `add_last`|O(1)|
|`count`, `to_text`, `find`|O(n)|
|`remove`|O(n)|
|`watch`|O(n)|
