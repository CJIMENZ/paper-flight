#pragma once
#include "CoreMinimal.h"
#include "GameFramework/GameModeBase.h"
#include "GameFramework/HUD.h"
#include "FlightMode.generated.h"
UCLASS()
class AFlightMode : public AGameModeBase {
 GENERATED_BODY()
public:
 AFlightMode();
};
UCLASS()
class AFlightHUD : public AHUD {
 GENERATED_BODY()
public:
 virtual void BeginPlay() override;
 virtual void DrawHUD() override;
 void UpdateFlight(float Dt);
 float Time=0, Alt=3, Speed=0, Flash=0;
 int32 Hits=0, Next=0, Streak=0, Best=0;
 bool Playing=false, Pause=false, Demo=false;
 UPROPERTY() TObjectPtr<class ACameraActor> Lens;
 UPROPERTY() TObjectPtr<class UProceduralMeshComponent> Plane;
 UPROPERTY() TArray<TObjectPtr<AActor>> Gates;
 UPROPERTY() TObjectPtr<class UAudioComponent> Music;
};
