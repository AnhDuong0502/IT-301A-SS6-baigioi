"""Màn hình "Hoạt động gần đây" của ứng dụng Grab: sự kiện mới nhất hiện trước."""


def latest_first_v1(events):
    """List MỚI các sự kiện theo thứ tự mới nhất trước (events xếp từ cũ tới mới); không sửa events."""
    new_event=[]
    for i in range(len(events)):
        new_event+=[events[-1-i]]

    return new_event

def latest_first_v2(events):
    new_event = []

    for event in reversed(events):
        new_event += [event]

    return new_event



def recent_message(events, k):
    """Dòng hiển thị k sự kiện mới nhất, dùng giải pháp đã chọn."""
    if k<0:
        return "Số sự kiện cần hiện phải lớn hơn 0."

    if len(events)==0:
        return "Chưa có hoạt động nào."

    latest_events=[]
    for i in range(min(k,len(events))):
        latest_events+=[events[-1-i]]

    return f"{len(latest_events)} hoạt động gần nhất: {', '.join(latest_events)}"


if __name__ == "__main__":
    events = ["Đặt GrabBike", "Thanh toán 25.000đ", "Đánh giá 5 sao", "Đặt GrabFood", "Nhận ưu đãi"]
    print(latest_first_v2(events))
    print(recent_message(events, 3))
    print(recent_message(events, 10))
    print(recent_message([], 3))
    print(recent_message(events, 0))
    log = [f"SK{k}" for k in range(200000)]
    print(recent_message(log, 2), "| nhật ký gốc giữ nguyên:", log[0])
