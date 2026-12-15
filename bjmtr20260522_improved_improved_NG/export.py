from ultralytics import YOLO

model = YOLO("best.pt")
model.export(format="rknn", name="rk3588",opset=19)  # creates '/yolo26n_rknn_model'
