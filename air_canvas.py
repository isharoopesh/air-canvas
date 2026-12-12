import cv2
import mediapipe as mp
import numpy as np
import time

cap = cv2.VideoCapture(0)

# Initialize MediaPipe
BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path="hand_landmarker.task"
    ),
    running_mode=VisionRunningMode.VIDEO,
    num_hands=1
)

# Drawing colors
colors = [
    (0, 0, 255),
    (255, 0, 0),
    (0, 255, 0),
    (0, 255, 255),
    (255, 255, 255)
]

color_names = ["RED", "BLUE", "GREEN", "YELLOW", "WHITE"]

current_color = colors[0]

brush_thickness = 5

eraser_mode = False
eraser_thickness = 40

px, py = 0, 0
canvas = None
save_message = ""
save_message_time = 0
start_time = time.monotonic()

with HandLandmarker.create_from_options(options) as detector:

    while True:

        success, frame = cap.read()

        if not success:
            break

        frame = cv2.flip(frame, 1)

        h, w, c = frame.shape

        if canvas is None:
            canvas = np.zeros((h, w, 3), dtype=np.uint8)

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb
        )

        timestamp = int(
            (time.monotonic() - start_time) * 1000
        )

        result = detector.detect_for_video(
            mp_image,
            timestamp
        )
        # Create toolbar
        toolbar_width = w // 11

        # Colour buttons
        for i, color in enumerate(colors):

            x1 = i * toolbar_width
            x2 = (i + 1) * toolbar_width

            cv2.rectangle(
                frame,
                (x1, 0),
                (x2, 70),
                color,
                cv2.FILLED
            )

            # Highlight selected colour
            if current_color == color and not eraser_mode:
                cv2.rectangle(
                    frame,
                    (x1, 0),
                    (x2, 70),
                    (255, 255, 255),
                    3
                )

            cv2.putText(
                frame,
                color_names[i],
                (x1 + 3, 45),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.4,
                (0, 0, 0),
                2
            )

        # Eraser button
        eraser_x1 = 5 * toolbar_width

        cv2.rectangle(
            frame,
            (eraser_x1, 0),
            (6 * toolbar_width, 70),
            (200, 200, 200),
            cv2.FILLED
        )

        if eraser_mode:
            cv2.rectangle(
                frame,
                (eraser_x1, 0),
                (6 * toolbar_width, 70),
                (255, 255, 255),
                3
            )

        cv2.putText(
            frame, "ERASER",
            (eraser_x1 + 3, 45),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.4, (0, 0, 0), 2
        )

        # Clear button
        clear_x1 = 6 * toolbar_width

        cv2.rectangle(
            frame,
            (clear_x1, 0),
            (7 * toolbar_width, 70),
            (150, 150, 150),
            cv2.FILLED
        )

        cv2.putText(
            frame, "CLEAR",
            (clear_x1 + 3, 45),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.4, (0, 0, 0), 2
        )

        # Save button
        save_x1 = 7 * toolbar_width

        cv2.rectangle(
            frame,
            (save_x1, 0),
            (w, 70),
            (0, 200, 200),
            cv2.FILLED
        )

        cv2.putText(
            frame, "SAVE",
            (save_x1 + 3, 45),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.4, (0, 0, 0), 2
        )
        # Brush size buttons

        brush_sizes = [
            ("SMALL", 3),
            ("MEDIUM", 5),
            ("LARGE", 10)
        ]

        for i, (name, size) in enumerate(brush_sizes):

            button_x1 = (8 + i) * toolbar_width
            button_x2 = (9 + i) * toolbar_width

            cv2.rectangle(
                frame,
                (button_x1, 0),
                (button_x2, 70),
                (180, 180, 180),
                cv2.FILLED
            )

            # Highlight selected brush size
            if brush_thickness == size:
                cv2.rectangle(
                    frame,
                    (button_x1, 0),
                    (button_x2, 70),
                    (255, 255, 255),
                    3
                )

            cv2.putText(
                frame,
                name,
                (button_x1 + 3, 45),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.35,
                (0, 0, 0),
                2
            )
        if result.hand_landmarks:

            for hand in result.hand_landmarks:

                index_up = hand[8].y < hand[6].y
                middle_up = hand[12].y < hand[10].y

                x = int(hand[8].x * w)
                y = int(hand[8].y * h)

                # Selection mode
                if index_up and middle_up:

                    px, py = 0, 0

                    if y < 70:

                        selection = min(
                            x // toolbar_width,
                            10
                        )

                        if selection < 5:

                            current_color = colors[selection]
                            eraser_mode = False

                        elif selection == 5:

                            eraser_mode = True

                        elif selection == 6:

                            canvas = np.zeros(
                                (h, w, 3),
                                dtype=np.uint8
                            )

                        elif selection == 7:

                            filename = (
                                "air_canvas_"
                                + str(int(time.time()))
                                + ".png"
                            )

                            cv2.imwrite(filename, canvas)

                            print("Drawing saved:", filename)
                            save_message = "DRAWING SAVED SUCCESSFULLY!"
                            save_message_time = time.time()
                        elif selection == 8:
                            brush_thickness = 3

                        elif selection == 9:
                            brush_thickness = 5

                        elif selection == 10:
                            brush_thickness = 10
                            
                # Drawing mode
                elif index_up and not middle_up:

                    if y > 70:

                        if px == 0 and py == 0:
                            px, py = x, y

                        if eraser_mode:

                            cv2.line(
                                canvas,
                                (px, py),
                                (x, y),
                                (0, 0, 0),
                                eraser_thickness
                            )

                        else:

                            cv2.line(
                                canvas,
                                (px, py),
                                (x, y),
                                current_color,
                                brush_thickness
                            )

                        px, py = x, y

                else:
                    px, py = 0, 0

                cv2.circle(
                    frame,
                    (x, y),
                    8,
                    (0, 255, 0),
                    -1
                )

        else:
            px, py = 0, 0

        # Display mode

        if eraser_mode:
            mode = "ERASER"
            selected = "ERASER"
        else:
            mode = "DRAWING"
            selected = color_names[colors.index(current_color)]

        cv2.putText(
            frame,
            "MODE: " + mode,
            (20, 110),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

        cv2.putText(
            frame,
            "COLOR: " + selected,
            (20, 145),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )
        # Save confirmation message

        if time.time() - save_message_time < 2:

            cv2.putText(
                frame,
                save_message,
                (w // 2 - 200, h - 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

        # Combine webcam and canvas
        output = cv2.add(frame, canvas)

        cv2.imshow("Air Canvas", output)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()