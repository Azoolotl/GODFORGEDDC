from pathlib import Path
import sys

root = Path(sys.argv[1])
java_root = root / "src/main/java"

# Entity positions were renamed in the Minecraft 1.21.11 mappings.
for path in java_root.rglob("*.java"):
    source = path.read_text(encoding="utf-8")
    updated = source.replace("getPos()", "getEntityPos()")
    if updated != source:
        path.write_text(updated, encoding="utf-8")

# HitResult and BlockHitResult keep getPos(); only Entity#getPos was renamed.
for relative_path, patterns in [
    ("ability/AzureVoidAbilities.java", [("hit.getEntityPos()", "hit.getPos()")]),
    ("ability/CataclysmAbilities.java", [
        ("ceiling.getEntityPos()", "ceiling.getPos()"),
        ("hit.getEntityPos()", "hit.getPos()"),
    ]),
    ("entity/Targeting.java", [("h.getEntityPos()", "h.getPos()")]),
]:
    path = java_root / "dev/azoolotl/godforged" / relative_path
    source = path.read_text(encoding="utf-8")
    for old, new in patterns:
        source = source.replace(old, new)
    path.write_text(source, encoding="utf-8")

# ModelPart and ModelTransform now use origin terminology.
model = java_root / "dev/azoolotl/godforged/client/boss/ForgemasterModel.java"
source = model.read_text(encoding="utf-8")
updated = (source.replace("ModelTransform.pivot(", "ModelTransform.origin(")
          .replace(".setPivot(", ".setOrigin(")
          .replace(".pivotX", ".originX")
          .replace(".pivotY", ".originY")
          .replace(".pivotZ", ".originZ"))
model.write_text(updated, encoding="utf-8")

# Do not accidentally narrow Entity#setFlag's protected visibility.
boss = java_root / "dev/azoolotl/godforged/entity/boss/ForgemasterEntity.java"
source = boss.read_text(encoding="utf-8")
source = source.replace("setFlag(", "setBossFlag(")
source = source.replace("Config.", "dev.azoolotl.godforged.data.Config.")
boss.write_text(source, encoding="utf-8")

# 1.21.11 command permissions use PermissionPredicate.
compat = java_root / "dev/azoolotl/godforged/util/Compat.java"
source = compat.read_text(encoding="utf-8")
source = source.replace(
    "import net.minecraft.server.command.ServerCommandSource;",
    "import net.minecraft.server.command.ServerCommandSource;\n"
    "import net.minecraft.command.permission.Permission;\n"
    "import net.minecraft.command.permission.PermissionLevel;"
)
source = source.replace(
    "return source.hasPermissionLevel(2);",
    "return source.getPermissions().hasPermission(new Permission.Level(PermissionLevel.ADMINS));"
)
source = source.replace(
    "e.velocityModified = true;",
    "e.addVelocity(0.0, 0.0, 0.0); // schedules the 1.21.11 velocity tracker update"
)
compat.write_text(source, encoding="utf-8")

# Mixin invoker for starting cosmetic client-side gliding (Entity#setFlag is protected).
accessor = java_root / "dev/azoolotl/godforged/mixin/EntityFlagAccessor.java"
accessor.write_text(
    "package dev.azoolotl.godforged.mixin;\n\n"
    "public interface EntityFlagAccessor {\n"
    "    int GODFORGED_GLIDING_FLAG_INDEX = 7;\n"
    "    void godforged$setFlag(int flag, boolean value);\n"
    "}\n",
    encoding="utf-8"
)
entity_mixin = java_root / "dev/azoolotl/godforged/mixin/EntityMixin.java"
source = entity_mixin.read_text(encoding="utf-8")
if "org.spongepowered.asm.mixin.gen.Invoker" not in source:
    source = source.replace(
        "import org.spongepowered.asm.mixin.Mixin;",
        "import org.spongepowered.asm.mixin.Mixin;\n"
        "import org.spongepowered.asm.mixin.gen.Invoker;"
    )
if "implements EntityFlagAccessor" not in source:
    source = source.replace(
        "public abstract class EntityMixin {",
        "public abstract class EntityMixin implements EntityFlagAccessor {\n"
        "    @Invoker(\"setFlag\")\n"
        "    protected abstract void godforged$invokeSetFlag(int flag, boolean value);\n\n"
        "    @Override\n"
        "    public void godforged$setFlag(int flag, boolean value) {\n"
        "        godforged$invokeSetFlag(flag, value);\n"
        "    }\n"
    )
entity_mixin.write_text(source, encoding="utf-8")

client_compat = java_root / "dev/azoolotl/godforged/client/ClientCompat.java"
source = client_compat.read_text(encoding="utf-8")
source = source.replace(
    "import net.minecraft.client.world.ClientWorld;",
    "import net.minecraft.client.world.ClientWorld;\n"
    "import dev.azoolotl.godforged.mixin.EntityFlagAccessor;"
)
source = source.replace(
    "if (on) e.startGliding();\n        else e.stopGliding();",
    "if (on) ((EntityFlagAccessor) (Object) e).godforged$setFlag("
    "EntityFlagAccessor.GODFORGED_GLIDING_FLAG_INDEX, true);\n"
    "        else e.stopGliding();"
)
client_compat.write_text(source, encoding="utf-8")

# The master(...) PositionedSoundInstance helpers were removed; ui(...) has the same arguments.
client = java_root / "dev/azoolotl/godforged/client/GodForgedClient.java"
source = client.read_text(encoding="utf-8").replace(
    "PositionedSoundInstance.master(", "PositionedSoundInstance.ui("
)
client.write_text(source, encoding="utf-8")

print("Applied GODFORGED 1.21.11 compatibility patch.")
