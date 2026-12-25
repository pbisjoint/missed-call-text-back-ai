package film.mx; import net.minecraft.client.multiplayer.PlayerInfo; import net.minecraft.world.entity.player.PlayerSkin; import org.spongepowered.asm.mixin.Mixin; import org.spongepowered.asm.mixin.gen.Accessor;
@Mixin(value=PlayerInfo.class,remap=false) public interface MxInfo { @Accessor("field_45607") void filmSkin(java.util.function.Supplier<PlayerSkin> s); }
