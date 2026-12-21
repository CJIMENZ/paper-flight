using UnrealBuildTool;
public class PaperFlightEditorTarget : TargetRules {
 public PaperFlightEditorTarget(TargetInfo target) : base(target) {
 Type = TargetType.Editor;
 DefaultBuildSettings = BuildSettingsVersion.Latest;
 ExtraModuleNames.Add("PaperFlight");
 }
}
