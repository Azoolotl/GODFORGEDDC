# GODFORGEDDC

A ready-to-build Fabric mod workspace for **Minecraft Java 1.21.11**.

This repository includes the Gradle/Loom build setup, Fabric metadata, Java compatibility settings, a minimal main/client entrypoint, and a GitHub Actions workflow that builds and uploads the remapped mod JAR.

## Toolchain

| Component | Version |
|---|---|
| Minecraft | 1.21.11 |
| Mod bytecode target | Java 21 |
| Build JDK | Java 25 |
| Fabric Loader | 0.20.1 |
| Fabric API | 0.141.7+1.21.11 |
| Fabric Loom | 1.19-SNAPSHOT |
| Yarn mappings | 1.21.11+build.6 |
| Gradle | 9.8.2 |

**Why two Java versions?** The current Loom 1.19 plugin needs Java 25 to run Gradle. The build explicitly compiles the mod with `--release 21`, so the resulting mod bytecode remains compatible with Minecraft 1.21.11's Java 21 runtime. Use a Java 25 JDK to build locally; players still use Java 21 or newer to run Minecraft 1.21.11.

Yarn is selected to match the existing 1.21.11 code style used for this project. Minecraft 1.21.11 is the final release for which Fabric's Yarn mappings are maintained; for Minecraft 26.1 or newer, migrate to Mojang's unobfuscated names.

## Build locally

1. Install a Java 25 JDK and Gradle 9.8.2.
2. Open a terminal in the repository root.
3. Run:

```bash
gradle clean build
```

On Windows, run the same command from PowerShell or Command Prompt.

The production/remapped mod JAR is generated in:

```
build/libs/
```

Use the JAR without the `-dev` suffix in your Minecraft Fabric `mods` folder. The `-dev` JAR is intended for development only.

## Build on GitHub

Every push and pull request runs the build workflow in `.github/workflows/build.yml`. You can also start it manually from the repository's **Actions** tab. A successful run uploads the JAR as an artifact named `GODFORGEDDC-<commit>`.

## Where source code goes

- Common/server-safe code: `src/main/java/`
- Client-only code: `src/client/java/`
- Mod metadata and assets: `src/main/resources/`

The starter entrypoints only log that the mod has initialized. Replace or extend them with the actual GODFORGEDDC source code; the build configuration is already prepared to compile and remap it.

## Important

This repository currently contains a buildable starter project, not the full GODFORGED gameplay implementation. Add the actual source files and resources before expecting the finished mod's features in the output JAR.
