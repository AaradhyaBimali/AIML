import cv2
from function import *

for action in actions:
    for sequence in range(no_sequences):
        os.makedirs(os.path.join(DATA_PATH, actions, str(sequence)), exist_ok=True)

    
    with mp_hands.Hands(
        model_complexity=0,
        min_detection_confidence=0.3,
        min_tracking_confidence=0.3
    ) as hands:
        exit_flag = False
        for action in actions:
            if exit_flag:
                break
            for sequence in range(no_sequences):
                if exit_flag:
                    break
                for frame_num in range(sequence_length):
                    frame=cv2.imread(f'image/{action}/{frame_num+sequence*sequence_length}.png')

                    if frame is None:
                        print("Image not found")
                        continue

                    image, results = mediapipe_detection(frame, hands)

        
                if results.multi_hand_landmarks:
                    print(f'Hand detected for action {action}, sequence {sequence}, frame {frame_num}')
                else:
                    print(f'No hand detected for action {action}, sequence {sequence}, frame {frame_num}')

                draw_landmarks(image, results)

                message=(f'Collecting data for action {action}, sequence {sequence}, frame {frame_num}')
                cv2.putText(image, message, (15,12), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,255),1,cv2.LINE_AA)
                cv2.imshow('OpenCV Feed', image)
                
                keypoints=extract_keypoints(results)
                npy_path=os.path.join(DATA_PATH, action, str(sequence), str(frame_num))
                np.save(npy_path, keypoints)


                if cv2.waitKey(10) & 0xFF==ord('q'):
                    exit_flag = True
                    break

cv2.destroyAllWindows()

 
