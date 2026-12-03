import grpc

import service_pb2
import service_pb2_grpc


def tampilkan(response):
    print(f"ID        : {response.id}")
    print(f"Kode Dept : {response.kode_dept}")
    print(f"NPP       : {response.npp}")
    print(f"Nama      : {response.nama}")
    print(f"Aktif     : {response.aktif}")
    print(f"Gaji      : {response.gaji:.2f}")


def run_client():
    # Buat koneksi (channel) ke server
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = service_pb2_grpc.SdmServiceStub(channel)

        # Request dengan id yang ada
        request = service_pb2.SdmRequest(id=1)
        try:
            response = stub.GetSdm(request)
            tampilkan(response)
        except grpc.RpcError as e:
            print(f"Error: {e.code()} - {e.details()}")

        # Request dengan id yang tidak ada
        request_not_found = service_pb2.SdmRequest(id=10000)
        try:
            response = stub.GetSdm(request_not_found)
            tampilkan(response)
        except grpc.RpcError as e:
            print(f"Error: {e.code()} - {e.details()}")


if __name__ == "__main__":
    run_client()
