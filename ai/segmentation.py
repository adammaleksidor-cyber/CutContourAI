from ultralytics import YOLO


class Segmentation:

    def __init__(self):

        print("Ładowanie modelu AI...")

        self.model = YOLO("yolo11n-seg.pt")

        print("Model AI gotowy.")

    def detect(self, image_path):

        results = self.model.predict(
            source=image_path,
            save=False,
            verbose=False,
            conf=0.25
        )

        if len(results) == 0:
            print("Brak wyników.")
            return results

        r = results[0]

        print("========== WYNIKI ==========")

        if r.boxes is not None:
            print("Liczba obiektów:", len(r.boxes))

            for i, box in enumerate(r.boxes):
                print(
                    i,
                    box.cls.item(),
                    box.conf.item()
                )

        if r.masks is None:
            print("BRAK MASK")

        else:
            print("Maski:", len(r.masks.data))

        print("============================")

        return results