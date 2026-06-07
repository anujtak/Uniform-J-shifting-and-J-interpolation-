program interpolation
implicit none

!----------------------------------
! Precision and grid
!----------------------------------
integer, parameter :: d = selected_real_kind(15,305)
integer, parameter :: n = 2301

!----------------------------------
! Arrays for known J blocks
!----------------------------------
real(d) :: ecol(n)
real(d) :: sigL(n), sigH(n)
real(d) :: isig(n)

!----------------------------------
! Indices
!----------------------------------
integer :: i, j, k

!----------------------------------
! J values and reference energies
!----------------------------------
integer :: JL, JH, JI
real(d) :: EL, EH, EI

!----------------------------------
! File handling
!----------------------------------
character(len=40) :: fileL, fileH, fileO
integer :: uL, uH, uO

!==================================
! Loop over available J blocks
!==================================

!==================================
! Available J blocks (explicit list)
!==================================
integer, parameter :: nJ = 10
integer :: Jlist(nJ)
integer :: idx

Jlist = (/ 0, 10, 30, 60, 90, 100, 120, 150, 180, 210 /)

!==================================
! Loop over available J blocks
!==================================
do idx = 1, nJ-1

   JL = Jlist(idx)
   JH = Jlist(idx+1)

   write(fileL,'("v0.j1.J",I0,".prob")') JL
   write(fileH,'("v0.j1.J",I0,".prob")') JH

   uL = 20 + JL
   uH = 30 + JL

   open(unit=uL, file=fileL, status="old")
   open(unit=uH, file=fileH, status="old")

   do i = 1, n
      read(uL,*) ecol(i), sigL(i)
      read(uH,*) ecol(i), sigH(i)
   enddo

   close(uL)
   close(uH)

   ! ---- your interpolation for intermediate J goes here ----

!enddo


!do JL = 0, 190, 30

!   JH = JL + 10

!   write(fileL,'("v0.j1.J",I0,".prob")') JL
!   write(fileH,'("v0.j1.J",I0,".prob")') JH

!   uL = 20 + JL
!   uH = 30 + JL

!   open(unit=uL, file=fileL, status="old")
!   open(unit=uH, file=fileH, status="old")

!   do i = 1, n
!      read(uL,*) ecol(i), sigL(i)
!      read(uH,*) ecol(i), sigH(i)
!   enddo

!   close(uL)
!   close(uH)

   !----------------------------------
   ! Reference energies (same role as original E0,E1,...)
   !----------------------------------
   EL = dble(JL) * (dble(JL) + 1.0d0)
   EH = dble(JH) * (dble(JH) + 1.0d0)

   !==================================
   ! Interpolate intermediate J
   !==================================
   do JI = JL + 1, JH - 1

      EI = dble(JI) * (dble(JI) + 1.0d0)

      write(fileO,'("shift_v0.j1.J",I0,".prob")') JI
      uO = 100 + JI

      open(unit=uO, file=fileO)

      do i = 1, n
         isig(i) = ((EI - EL) * sigH(i) + (EH - EI) * sigL(i)) / (EH - EL)
         write(uO,*) ecol(i), isig(i)
      enddo

      close(uO)

   enddo

enddo

end program interpolation

