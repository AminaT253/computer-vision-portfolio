import cv2
import numpy as np

cap = cv2.VideoCapture(0)
colors = {
    'BLUE': [((95, 150, 100), (135, 255, 255))],
    'GREEN': [((40, 150, 100), (85, 255, 255))],
    'RED': [((0, 150, 100), (10, 255, 255)), ((170, 150, 100), (179, 255, 255))]
}
box_colors = {'BLUE': (255, 0, 0), 'GREEN': (0, 255, 0), 'RED': (0, 0, 255)}
if not cap.isOpened():
    print('Connection Error')
else:
    while True:
        ret, img = cap.read()
        if not ret:
            print('Frame Error')
            break
        objects = []
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        all_masks = np.zeros(hsv.shape[:2], dtype=np.uint8)
        for color_name, ranges in colors.items():
            mask = np.zeros(hsv.shape[:2], dtype=np.uint8)
            for low_range, up_range in ranges:
                part = cv2.inRange(hsv, low_range, up_range)
                mask = cv2.bitwise_or(mask, part)
            kernel = np.ones((5, 5), np.uint8)
            opened = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
            contours, _ = cv2.findContours(opened, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            all_masks = cv2.bitwise_or(all_masks, opened)
            for contour in contours:
                area = cv2.contourArea(contour)
                if area > 300:
                    x, y, w, h = cv2.boundingRect(contour)
                    xc, yc = x + w // 2, y + h // 2
                    cv2.rectangle(img, (x, y), (x+w, y+h), box_colors[color_name], 3)
                    objects.append({'color': color_name, 'center': (xc, yc), 'area': area, 'bbox': (x, y, w, h)})
                    cv2.circle(img, (xc, yc), 3, (0, 0, 255), -1)
                    cv2.putText(img, f'Center: ({xc}, {yc})', (x, max(y-10, 15)), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        cv2.putText(img, f'Objects: {len(objects)}', (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        cv2.imshow('Image', img)
        cv2.imshow('Binary Mask', all_masks)
        if cv2.waitKey(1) == ord('q'):
            break
    cv2.destroyAllWindows()
cap.release()
