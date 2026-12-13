import os
import numpy as np
import onnxruntime as ort


class FraudPredictor:
    def __init__(self):
        model_path = os.getenv(
            "MODEL_PATH",
            "models/fraud_detection.onnx"
        )

        self.session = None

        if os.path.exists(model_path):
            self.session = ort.InferenceSession(
                model_path,
                providers=["CPUExecutionProvider"]
            )

    def predict(self, transaction):
        if self.session is None:
            raise RuntimeError("ONNX model is not available.")

        values = [
            transaction.Time,
            *transaction.V,
            transaction.Amount
        ]

        input_data = np.array(
            [values],
            dtype=np.float32
        )

        input_name = self.session.get_inputs()[0].name

        result = self.session.run(
            None,
            {input_name: input_data}
        )

        return result
