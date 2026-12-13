# Dragon Rider workspace instructions

<!-- Agent: Blobby (AI assistant using Copilot SDK in VS Code); model: not disclosed. -->

This workspace is a Maven multi-module Java project.

- Keep Java source and bytecode compatibility at Java 8, as set by the root Maven build.
- Check the relevant module's `pom.xml` and nearby code before making changes.
- Keep changes within the module or folder they belong to; update shared code only when needed.
- Add or update tests when changing behavior, and follow the existing style.
- Do not edit generated files under `target/`.
- For a module change, prefer `mvn -pl <module> -am test`; use the root Maven build for cross-module changes.
