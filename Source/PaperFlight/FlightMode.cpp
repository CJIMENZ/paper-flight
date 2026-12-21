#include "FlightMode.h"
#include "UnrealClient.h"
#include "Camera/CameraActor.h"
#include "Camera/CameraComponent.h"
#include "Components/InstancedStaticMeshComponent.h"
#include "Components/AudioComponent.h"
#include "Components/DirectionalLightComponent.h"
#include "Engine/Canvas.h"
#include "Engine/DirectionalLight.h"
#include "Engine/Engine.h"
#include "Engine/StaticMesh.h"
#include "Engine/World.h"
#include "GameFramework/PlayerController.h"
#include "Materials/MaterialInstanceDynamic.h"
#include "Misc/FileHelper.h"
#include "ProceduralMeshComponent.h"
#include "Sound/SoundWaveProcedural.h"
IMPLEMENT_PRIMARY_GAME_MODULE(FDefaultGameModuleImpl, PaperFlight, "PaperFlight");

static const float Heights[]={3,4.8,2,3.6,1.6,4.4,2.7,5,3,1.5,3.2,5.2,2.3,4.7,2.5,1.3,3.5,5.1,2.2,4,5.3,2.2,4.6,1.5,3.8,2,5,1.6,4.7,3};
static const TCHAR* Names[]={TEXT("NEON MILE"),TEXT("LANTERN ROW"),TEXT("RED MESA"),TEXT("CANOPY"),TEXT("SNOWFALL"),TEXT("DEEP BLUE")};
AFlightMode::AFlightMode(){HUDClass=AFlightHUD::StaticClass();DefaultPawnClass=nullptr;}

void AFlightHUD::BeginPlay(){
 Super::BeginPlay();
 // HUD actors default to hidden. The flight meshes share this actor.
 SetActorHiddenInGame(false);
 auto* W=GetWorld();
 Lens=W->SpawnActor<ACameraActor>();
 Lens->GetCameraComponent()->SetConstraintAspectRatio(false);
 Lens->GetCameraComponent()->SetFieldOfView(79.61f);
 Lens->SetActorRotation(FRotator(0,-90,0));
 PlayerOwner->bAutoManageActiveCameraTarget=false;
 PlayerOwner->SetViewTarget(Lens);
 auto* Base=LoadObject<UMaterialInterface>(nullptr,TEXT("/Engine/BasicShapes/BasicShapeMaterial.BasicShapeMaterial"));
 auto Tint=[&](FColor C){
  auto* M=UMaterialInstanceDynamic::Create(Base,this);
  M->SetVectorParameterValue(TEXT("Color"),FLinearColor::FromSRGBColor(C));return M;
 };
 for(int I=0;I<2;I++){
  auto* L=W->SpawnActor<ADirectionalLight>();
  auto* D=CastChecked<UDirectionalLightComponent>(L->GetLightComponent());
  D->SetMobility(EComponentMobility::Movable);D->SetCastShadows(false);
  D->SetIntensity(I?2.f:4.f);L->SetActorRotation(FRotator(I?-32:-49,I?125:-62,0));
 }
 TArray<FString> Lines;
 FFileHelper::LoadFileToStringArray(Lines,*(FPaths::ProjectContentDir()/TEXT("route.csv")));
 TMap<FString,UInstancedStaticMeshComponent*> Groups;
 for(const FString& Line:Lines){
  TArray<FString> V;Line.ParseIntoArray(V,TEXT(","));if(V.Num()!=12)continue;
  auto N=[&](int Id){return FCString::Atof(*V[Id]);};
  FString Key=V[0]+V[1]+V[2];
  auto*& Group=Groups.FindOrAdd(Key);
  if(!Group){
   Group=NewObject<UInstancedStaticMeshComponent>(this);
   FString Path=TEXT("/Engine/BasicShapes/")+V[1]+TEXT(".")+V[1];
   Group->SetStaticMesh(LoadObject<UStaticMesh>(nullptr,*Path));
   Group->SetMaterial(0,Tint(FColor::FromHex(V[2].Left(6))));
   Group->SetCollisionEnabled(ECollisionEnabled::NoCollision);Group->SetCastShadow(false);Group->RegisterComponent();
  }
  Group->AddInstance(FTransform(FRotator(N(10),N(11),N(9)),FVector(N(3),N(4)+400*N(0),N(5))*100,FVector(N(6),N(7),N(8))),true);
 }
 Plane=NewObject<UProceduralMeshComponent>(this);Plane->RegisterComponent();
 for(int I=0;I<3;I++){
  float S=I==0?1.f:-1.f;
  TArray<FVector> P={{115,0,0},{-89,91*S,42},{-48,0,0}};
  if(I==2)P={{115,0,0},{-48,0,0},{-64,0,-40}};
  TArray<int32> Tris={0,1,2,2,1,0};
  TArray<FVector> Norms;Norms.Init(FVector::UpVector,3);
  Plane->CreateMeshSection(I,P,Tris,Norms,{},{},{},false);
  Plane->SetMaterial(I,Tint(I==0?FColor::White:I==1?FColor(158,203,246):FColor(255,123,55)));
 }
 Music=NewObject<UAudioComponent>(this);Music->RegisterComponent();
 Demo=FParse::Param(FCommandLine::Get(),TEXT("FlightDemo"));
 UE_LOG(LogTemp,Display,TEXT("PaperFlight: %d set pieces ready"),Lines.Num());
}
void AFlightHUD::UpdateFlight(float Dt){
 auto Tap=[&](FKey K){return PlayerOwner->WasInputKeyJustPressed(K);};
 auto Down=[&](FKey K){return PlayerOwner->IsInputKeyDown(K);};
 if(Tap(EKeys::R)||(!Playing&&(Tap(EKeys::SpaceBar)||Tap(EKeys::Enter)||(Demo&&Time==0)))){
  Time=0;Alt=3;Speed=0;Next=Hits=Streak=0;Flash=0;Playing=true;Pause=false;
  Music->Stop();TArray<uint8> Bytes;
  if(FFileHelper::LoadFileToArray(Bytes,*(FPaths::ProjectContentDir()/TEXT("Run.wav")))&&Bytes.Num()>44){
   auto* Song=NewObject<USoundWaveProcedural>(this);Song->SetSampleRate(24000);Song->NumChannels=1;Song->Duration=60;
   Song->QueueAudio(Bytes.GetData()+44,Bytes.Num()-44);Music->SetSound(Song);Music->Play();
  }
 }
 if(Playing&&Tap(EKeys::P)){Pause=!Pause;Music->SetPaused(Pause);}
 if(!Playing||Pause)return;
 float Input=float(Down(EKeys::Up)||Down(EKeys::W)||Down(EKeys::SpaceBar))-float(Down(EKeys::Down)||Down(EKeys::S));
 if(Demo&&Next<30)Input=FMath::Clamp((Heights[Next]-Alt)*1.6f,-1.f,1.f);
 while(Dt>0){
  float H=FMath::Min(Dt,1.f/120);Dt-=H;
  Speed+=(Input*5-Speed)*H*7;Alt=FMath::Clamp(Alt+Speed*H,.65f,5.85f);
  Time+=H;Flash=FMath::Max(0.f,Flash-H);
  if(Next<30&&Time>=1+2*Next){
   bool Hit=FMath::Abs(Alt-Heights[Next])<=.92f;
   Hits+=Hit;Streak=Hit?Streak+1:0;Next++;Flash=.6f;
  }
 }
 if(Time>=60){Time=60;Playing=false;Music->Stop();Best=FMath::Max(Best,Hits);UE_LOG(LogTemp,Display,TEXT("PaperFlight finish %d/30"),Hits);}
}
void AFlightHUD::DrawHUD(){
 Super::DrawHUD();if(!Lens||!Canvas)return;
 if(Demo){
  static int32 Frame=0;
  if(Frame>1470){FPlatformMisc::RequestExit(false);return;}
  if(Frame%240==90||FParse::Param(FCommandLine::Get(),TEXT("FlightCapture"))){
   FScreenshotRequest::RequestScreenshot(FPaths::ProjectSavedDir()/FString::Printf(TEXT("flight%04d.png"),Frame),false,false);
  }
  Frame++;
 }
 UpdateFlight(Demo?1.f/24:FMath::Min(GetWorld()->GetDeltaSeconds(),.1f));
 int Zone=FMath::Min(5,int(Time/10));float X=(Time-Zone*10)*5;
 float W=Canvas->SizeX,H=Canvas->SizeY,U=FMath::Min(W/20,H/9);
 Lens->SetActorLocation(FVector(X+3,Zone*400+12*W/(20*U),3.25)*100);
 Plane->SetWorldLocationAndRotation(FVector(X,Zone*400,Alt)*100,FRotator(Speed*4,0,Speed*5+12));
 auto Ink=FLinearColor(.016f,.035f,.072f,.91f),Gold=FLinearColor(1,.77f,.22f),White=FLinearColor::White;
 auto Print=[&](FString T,float A,float B,float K,FLinearColor C){
  DrawText(T,C,A,B,GEngine->GetLargeFont(),K*U/68);
 };
 for(int I=Next;I<30&&I<=Next+1;I++){
  float A=W/2+((1+2*I-Time)*5-3)*U,B=H/2+(3.25f-Heights[I])*U;
  for(int J=0;J<48;J++){
   float Q=J*PI/24,R=(J+1)*PI/24;
   DrawLine(A+.43f*U*cosf(Q),B+1.09f*U*sinf(Q),A+.43f*U*cosf(R),B+1.09f*U*sinf(R),Gold,U*.08f);
  }
 }
 DrawRect(Ink,0,0,W,U*.8f);
 Print(FString::Printf(TEXT("0%d   /   %s"),Zone+1,Names[Zone]),U*.35f,.14f*U,1,White);
 Print(FString::Printf(TEXT("%02d  /  30      %02ds"),Hits,60-int(Time)),W-5*U,.14f*U,1,Gold);
 if(Flash>0)Print(Streak?FString::Printf(TEXT("STREAK  %d"),Streak):TEXT("MISSED"),W*.5f-U,1.1f*U,1,White);
 if(!Playing||Pause){
  DrawRect(Ink,W*.5f-6*U,H*.5f-1.5f*U,12*U,3*U);
  Print(Pause?TEXT("PAUSED"):Time==0?TEXT("PAPER FLIGHT"):FString::Printf(TEXT("%d / 30    BEST %d"),Hits,Best),W*.5f-5*U,H*.5f-1.2f*U,1.9f,Gold);
  Print(Pause?TEXT("P   Resume"):TEXT("SPACE   Fly     W / S   Steer     P   Pause     R   Retry"),W*.5f-5*U,H*.5f+.4f*U,.8f,White);
 }
}
