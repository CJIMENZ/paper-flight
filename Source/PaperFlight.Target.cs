using UnrealBuildTool;
public class PaperFlightTarget : TargetRules {
 public PaperFlightTarget(TargetInfo target) : base(target) {
 Type = TargetType.Game;
 DefaultBuildSettings = BuildSettingsVersion.Latest;
 ExtraModuleNames.Add("PaperFlight");
 }
}
