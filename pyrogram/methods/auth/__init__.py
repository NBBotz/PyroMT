#  PyroMT - Telegram MTProto API Client Library for Python
#  Copyright (C) 2024-present PyroMT Contributors
#  Licensed under the GNU Lesser General Public License v3.0

from .accept_terms_of_service import AcceptTermsOfService
from .change_phone_number import ChangePhoneNumber
from .check_password import CheckPassword
from .connect import Connect
from .disconnect import Disconnect
from .get_active_sessions import GetActiveSessions
from .get_option import GetOption
from .get_password_hint import GetPasswordHint
from .initialize import Initialize
from .log_out import LogOut
from .recover_password import RecoverPassword
from .resend_code import ResendCode
from .resend_phone_number_code import ResendPhoneNumberCode
from .reset_session import ResetSession
from .reset_sessions import ResetSessions
from .send_code import SendCode
from .send_phone_number_code import SendPhoneNumberCode
from .send_recovery_code import SendRecoveryCode
from .sign_in import SignIn
from .sign_in_bot import SignInBot
from .sign_up import SignUp
from .terminate import Terminate
from .terminate_all_other_sessions import TerminateAllOtherSessions
from .terminate_session import TerminateSession


class Auth(
    AcceptTermsOfService,
    ChangePhoneNumber,
    CheckPassword,
    Connect,
    Disconnect,
    GetActiveSessions,
    GetOption,
    GetPasswordHint,
    Initialize,
    LogOut,
    RecoverPassword,
    ResendCode,
    ResendPhoneNumberCode,
    ResetSession,
    ResetSessions,
    SendCode,
    SendPhoneNumberCode,
    SendRecoveryCode,
    SignIn,
    SignInBot,
    SignUp,
    Terminate,
    TerminateAllOtherSessions,
    TerminateSession,
):
    pass
