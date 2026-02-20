import sys
import world_builder
import engine

def run():
    arg,arg2,arg3="","",""
    force_reset = len(sys.argv) > 1 and sys.argv[1] == "RESET"
    if len(sys.argv) > 3 and sys.argv[1] == "PATH":
        arg3=sys.argv[2]
        arg2=sys.argv[3]
    elif len(sys.argv) > 2 and sys.argv[1] == "PATH":
            arg3=sys.argv[2]
    elif len(sys.argv) > 2 and sys.argv[1] == "RESET":
        arg2=sys.argv[2]
    elif len(sys.argv) > 2:
        arg=sys.argv[1]
        arg2=sys.argv[2]
    elif len(sys.argv) > 1:
        arg2=sys.argv[1]
        

    try:
        world_builder.bootstrap(force=force_reset)
        engine.enter_ghost_world(arg,arg2,arg3)
    except KeyboardInterrupt:
        print("\n🦊 Fox left the box. Bye!")
    except Exception as e:
        import traceback
        traceback.print_exc() 

if __name__ == "__main__":
    run()
