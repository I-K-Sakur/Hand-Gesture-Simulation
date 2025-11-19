    # Detect and send gesture
    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            gesture = detect_gesture(hand_landmarks)
            mp_drawing.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            # Send gesture to Unity
            sock.sendto(gesture.encode(), (UDP_IP, UDP_PORT))