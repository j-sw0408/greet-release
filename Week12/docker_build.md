# greet-docker Docker 이미지 build와 실행

## 실행 방법

`Week12/`에서 다음 두 명령을 입력한다.

```bash
docker build -t greet-docker .
docker run --rm greet-docker
```

## 실행 기록

```text
$ docker build -t greet-docker .
... (앞부분 생략)
#13 [stage-0 7/7] RUN uv sync --locked
#13 0.415 Resolved 2 packages in 1ms
#13 0.416    Building greet-docker @ file:///app
#13 2.156       Built greet-docker @ file:///app
#14 naming to docker.io/library/greet-docker:latest done
#14 unpacking to docker.io/library/greet-docker:latest 0.4s done
#14 DONE 2.8s

$ docker image ls greet-docker
IMAGE                 ID             DISK USAGE   CONTENT SIZE   EXTRA
greet-docker:latest   cd7391a3f4f3        250MB         64.6MB        

$ docker run --rm greet-docker
Hello, Docker!

$ docker run --rm greet-docker greet-docker Hee
Hello, Hee!
```
