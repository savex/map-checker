from .webserver import agent_server


def entrypoint():
    agent_server()


if __name__ == '__main__':
    entrypoint()
