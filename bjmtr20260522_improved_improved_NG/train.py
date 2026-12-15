from ultralytics import YOLO

# 必须加上这一行判断，只有主进程才会执行下面的代码
if __name__ == '__main__':
    model = YOLO("yolo26n.pt")

    # 开始训练
    model.train(data="datasets.yaml", epochs=2, imgsz=640)
    
    #导出模型 (你之前注释掉了，需要时再打开)
    #model.export(format="rknn", name="rk3588",opset=19)  # creates '/yolo26n_rknn_model'#linux下面才能运行这行，windows下面不能运行这行
    print("Training has finished!")
