
from typing import List

import cv2
import numpy as np
import onnxruntime
from huggingface_hub import hf_hub_download


class Layout:

    @staticmethod
    def preprocess(
        img: np.ndarray, input_size: tuple, swap: tuple = (2, 0, 1)
    ) -> tuple[np.ndarray, float]:
        pass

    @staticmethod
    def nms(boxes: np.ndarray, scores: np.ndarray, nms_thr: float) -> List[int]:
        pass

    @staticmethod
    def multiclass_nms(
        boxes: np.ndarray,
        scores: np.ndarray,
        nms_thr: float,
        score_thr: float,
        class_agnostic: bool = True,
    ) -> np.ndarray:
        pass

    @staticmethod
    def multiclass_nms_class_aware(
        boxes: np.ndarray, scores: np.ndarray, nms_thr: float, score_thr: float
    ) -> np.ndarray:
        pass

    @staticmethod
    def multiclass_nms_class_agnostic(
        boxes: np.ndarray, scores: np.ndarray, nms_thr: float, score_thr: float
    ) -> np.ndarray:
        pass

    @staticmethod
    def postprocess(
        outputs: np.ndarray, img_size: tuple, p6: bool = False
    ) -> np.ndarray:
        pass


class XYCut:

    @staticmethod
    def projection_by_bboxes(boxes: np.array, axis: int) -> np.ndarray:
        pass

    @staticmethod
    def split_projection_profile(
        arr_values: np.array, min_value: float, min_gap: float
    ):
        pass

    @staticmethod
    def recursive_xy_cut(boxes: np.ndarray, indices: List[int], res: List[int]):
        pass


class LayoutPredictor:

    H = 1024
    W = 768

    def __init__(self, model_name: str, model_file: str):
        """
        Initializes the LayoutPredictor class.
        Downloads the model specified by `model_name` and `model_file` from the Hugging Face Model Hub.
        Creates an inference session using the downloaded model.
        """
        model_path = hf_hub_download(model_name, model_file)
        self.ort_session = onnxruntime.InferenceSession(
            model_path, providers=["CUDAExecutionProvider", "CPUExecutionProvider"]
        )
        self.categorys = {
            0: "Caption",
            1: "Footnote",
            2: "Formula",
            3: "List-item",
            4: "Page-footer",
            5: "Page-header",
            6: "Picture",
            7: "Section-header",
            8: "Table",
            9: "Text",
            10: "Title",
        }

    def __call__(self, img):
        """
        Predicts the layout of the input image.

        Args:
            img (numpy.ndarray): Input image.

        Returns:
            list: List of dictionaries containing the predicted layout information.
                Each dictionary contains the type of the element and its bounding box coordinates.
        """
        image, ratio = Layout.preprocess(img, (self.H, self.W))
        res = self.ort_session.run(["output"], {"images": image[np.newaxis, :]})[0]
        predictions = Layout.postprocess(res, (self.H, self.W), p6=False)[0]
        boxes = predictions[:, :4]
        scores = predictions[:, 4, None] * predictions[:, 5:]
        boxes_xyxy = np.ones_like(boxes)
        boxes_xyxy[:, 0] = boxes[:, 0] - boxes[:, 2] / 2.0
        boxes_xyxy[:, 1] = boxes[:, 1] - boxes[:, 3] / 2.0
        boxes_xyxy[:, 2] = boxes[:, 0] + boxes[:, 2] / 2.0
        boxes_xyxy[:, 3] = boxes[:, 1] + boxes[:, 3] / 2.0
        boxes_xyxy /= ratio
        dets = Layout.multiclass_nms(boxes_xyxy, scores, nms_thr=0.15, score_thr=0.3)
        result = []
        if dets is None:
            return result
        scores = dets[:, 4]
        final_cls_inds = dets[:, 5]
        final_boxes = dets[:, :4].astype("int")

        for box_idx, box in enumerate(final_boxes):
            result.append(
                {"type": self.categorys[int(final_cls_inds[box_idx])], "bbox": box}
            )
        return result
