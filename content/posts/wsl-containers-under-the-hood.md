---
title: "WSL containers, under the hood"
date: "2026-12-27T03:38:00Z"
slug: "wsl-containers-under-the-hood"
draft: false
aliases:
  - "/2026/12/27/wsl-containers-under-the-hood/"
categories:
  - "Windows"
  - "WSL"
  - "Containers"
---

Docker Desktop has become the default answer to running Linux containers on Windows. That doesn't mean it has ever been the only answer. Docker Engine inside WSL, Podman and other approaches already work. WSL Containers (`wslc`) is Microsoft's attempt to make container management a first-party Windows capability.

It is not, however, Docker with a different name. WSLc adds a native Windows CLI and API around WSL, Host Compute Service and a user-owned container session. That makes it potentially useful for Windows applications that need to manage Linux workloads directly, but less compelling for teams that already have mature Docker-based workflows.

WSL Containers (`wslc`) reached general availability in September 2026. It provides a Windows CLI for building and running Linux containers, plus an API that lets Windows applications manage them directly. The CLI is familiar. The architecture behind it is more interesting.

Microsoft documents the feature in [WSL container](https://learn.microsoft.com/en-us/windows/wsl/wsl-container) and provides a step-by-step [Get started with containers on WSL](https://learn.microsoft.com/en-us/windows/wsl/tutorials/wsl-containers) guide.

## The Linux VM hasn't gone away

Linux containers still need a Linux kernel. WSLc does not make Linux containers native Windows processes. Microsoft uses a Linux virtual machine, created through Windows' Host Compute Service (HCS), to execute the workloads.

That is the first distinction worth keeping in mind when discussing efficiency. Removing Docker Desktop's UI and associated software does not remove the VM boundary, the Linux kernel, or the cost of sharing storage and networking between Windows and Linux.

What WSLc changes is the management model around that VM.

## A different session model

The central Windows components are:

- `wslc.exe`, the user-facing container CLI.
- `wslservice.exe`, the privileged WSL service capable of creating VMs through HCS.
- `wslcsession.exe`, a child process that runs on behalf of the calling user and manages the container session.
- The Linux VM, in which Linux container workloads execute.

A simplified control path looks like this:

```text
Windows user / application
          |
          v
       wslc.exe
          |
          v
   wslservice.exe  (privileged)
          |
          | creates VM and user session process
          v
   wslcsession.exe (calling user's context)
          |
          | container operations, mounts, port bindings
          v
      Linux VM
          |
          v
    Linux containers
```

Microsoft's engineering description makes an important distinction from conventional WSL management: `wslservice.exe` does **not** retain ownership of the WSLc VM. Instead, it creates `wslcsession.exe`, which performs session operations under a less-privileged user context. Separate sessions live in separate processes.

That is a meaningful security design choice. Creating a VM is a privileged operation; managing an application's containers should not require every operation to execute with those privileges.

This is improved privilege separation, not magic isolation. Mounts, devices and networking still determine what containers can reach, and the API must enforce the appropriate boundaries. The architecture reduces the privileged surface involved in normal session management, but it does not eliminate every residual risk.

## Storage: three different concerns

Storage is easy to overlook when a quick `run` command succeeds. It becomes important when applications need persistence, predictable performance or recovery.

### Per-session VHDs

Each WSLc session has a virtual hard disk containing its state: images, containers, networks and volumes. Microsoft's documented CLI session directory is:

```text
%AppData%\Local\wslc\sessions
```

The useful architectural point is that WSLc session state is not simply stored inside an arbitrary existing Ubuntu or Debian distribution.

### Windows bind mounts through virtiofs

WSLc can share Windows directories with Linux containers. Microsoft describes a Windows path being exposed into the Linux VM using `virtiofs`, mounted inside the VM, then bind-mounted into the container.

```text
Windows directory
      |
      | virtiofs
      v
Linux VM mount (/mnt/...)
      |
      | container bind mount
      v
Container path
```
### VHD-backed volumes

WSLc also provides VHD-backed volumes, useful where a native Linux filesystem or an explicit volume size is required. Microsoft's example is:

```powershell
wslc volume create --driver vhd -o SizeBytes=200000000 my-volume
wslc container run -v my-volume:/volume -it debian:latest findmnt /volume
```

Microsoft's example shows an `ext4` filesystem inside the container.

This is a materially different storage choice from mounting a Windows directory. For database workloads or tools expecting Linux filesystem behaviour, that distinction may matter more than which container CLI starts the process.

And as with any container runtime, the container's disposable writable layer should not be mistaken for a persistence strategy.

## Networking: Consommé, not just another port forward

Microsoft documents a networking model called **Consommé**. Rather than simply describing it as conventional VM NAT, its architecture sends Ethernet frames from the Linux VM to a virtio queue. A Windows process running on behalf of the session user reads those frames and provides services including DNS responses, TCP/UDP routing and port mapping.

```text
Container network traffic
           |
           v
       Linux VM
           |
       virtio queue
           |
           v
Windows user-context process
           |
     DNS / routing /
      port mapping
           |
           v
   Windows network stack
```

Microsoft says this arrangement lets outbound traffic flow on behalf of the session owner, improving compatibility with Windows VPN and firewall arrangements. That is a documented design goal, and you should not consider it evidence that a particular VPN, proxy or firewall policy will behave correctly. Try it yourself and let me know.

For a basic published service, Microsoft documents:

```powershell
wslc run -it --rm -d -p 8080:80 --name web nginx
curl localhost:8080
```

## The API may matter more than the CLI

The most consequential addition may be the Windows-facing API, distributed through the `Microsoft.WSL.Containers` NuGet package. Microsoft's documentation describes objects including `WslcService`, `Session`, `Container` and `Process`. Applications can manage images and container lifecycles, communicate with Linux processes through standard streams and configure mounts and networking. GPU access is also documented.

This opens an interesting design space for Windows applications that need a managed Linux execution environment. A test harness, local development tool or application using Linux-specific components could manage its own session rather than instruct users to install and configure a separate desktop container product.

It is also essential not to confuse the **WSL Containers API** with the **Docker Engine API**. The existence of the former does not provide compatibility with tools expecting the latter. The API package is documented in Microsoft's [WSL container overview](https://learn.microsoft.com/en-us/windows/wsl/wsl-container), along with the `WslcService`, `Session`, `Container` and `Process` objects.

## Docker Desktop, Podman and WSLc solve overlapping problems

All three can support Linux-container workflows on Windows, but they do not expose identical operational interfaces.

Docker Desktop combines Docker's container engine and tooling with a desktop management experience. Podman provides a daemonless engine on Linux and uses a Podman machine on Windows. WSLc integrates container execution into WSL with a native Windows CLI and API.

The current documentation should also be read with ecosystem compatibility in mind. WSLc does not present itself as a Docker-compatible API, and it does not provide a direct replacement for native Docker Compose workflows. Existing Docker-oriented tooling may require adaptation or may not be usable.

## What I would test before using it operationally

The architecture is promising, but the questions that determine operational suitability are not answered by launching an Nginx container:

- **Lifecycle:** What survives a Windows reboot, session crash or interrupted update?
- **Isolation:** What host resources can a container reach through mounts, devices and networking?
- **Storage:** How do Windows bind mounts compare with VHD-backed volumes under metadata-heavy and write-heavy loads?
- **Networking:** What happens with corporate VPNs, proxies, DNS changes and firewall policy?
- **Observability:** Can failures be traced through the Windows session process and Linux workload?
- **Automation:** Which existing Docker-based tools require adaptation or cannot be used?
- **Performance:** What is the actual cold-start, idle-memory and sustained-workload difference against Docker Desktop and Podman?

Those are proposed tests, I haven't performed them myself yet.

## Conclusion

WSL Containers is not merely a new spelling for `docker run`. Microsoft's documented architecture introduces a user-owned session process, separates privileged VM creation from routine container operations, uses per-session storage and virtiofs mounts, and implements a Windows-integrated networking model called Consommé.

My assessment is that WSLc is a credible first-party option for Windows developers, especially where a Windows application benefits from managing Linux containers directly. Whether it replaces Docker Desktop or Podman in a particular environment depends less on the familiar CLI than on API compatibility, orchestration requirements, storage behaviour and operational controls.

It is worth watching, but it is not yet a reason for Docker Desktop or Podman users to rebuild their workflows.
