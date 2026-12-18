from functools import lru_cache

from PySide6.QtCore import Qt, QRectF, QSize, QPointF, QElapsedTimer, QTimer
from PySide6.QtGui import QColor, QFont, QImageIOHandler, QImageReader, QLinearGradient, QPainter, QPainterPath, QPen, QPixmap
from PySide6.QtWidgets import QWidget

CENTER = Qt.AlignmentFlag.AlignCenter


def group_photos(paths):
    portrait, square, landscape, unreadable = [], [], [], []
    for path in paths:
        reader = QImageReader(str(path))
        size = reader.size()
        if size.isEmpty():
            unreadable.append(path)
            continue
        if reader.transformation() & QImageIOHandler.Transformation.TransformationRotate90:
            size.transpose()
        if size.width() == size.height():
            square.append(path)
        elif size.width() < size.height():
            portrait.append(path)
        else:
            landscape.append(path)
    return (portrait, square, landscape), unreadable


@lru_cache(maxsize=10)
def load_photo(path):
    reader = QImageReader(str(path))
    reader.setAutoTransform(True)
    size = reader.size()
    if max(size.width(), size.height()) > 1600:
        reader.setScaledSize(size.scaled(QSize(1600, 1600), Qt.AspectRatioMode.KeepAspectRatio))
    image = reader.read()
    if image.isNull():
        raise ValueError(reader.errorString())
    return QPixmap.fromImage(image)


def cover(p, path, rect, radius):
    cut = QPainterPath()
    cut.addRoundedRect(rect, radius, radius)
    try:
        photo = load_photo(path)
    except ValueError as error:
        p.save()
        p.fillPath(cut, QColor('#243349'))
        p.setPen(QColor('#fff9ec'))
        p.drawText(rect, CENTER | Qt.TextFlag.TextWordWrap, f'照片读取失败\n{error}')
        p.restore()
        return cut
    scale = min(photo.width() / rect.width(), photo.height() / rect.height())
    w, h = rect.width() * scale, rect.height() * scale
    p.save()
    p.setClipPath(cut)
    p.drawPixmap(rect, photo, QRectF((photo.width()-w)/2, (photo.height()-h)/2, w, h))
    p.restore()
    return cut


def heart(p, x, y):
    p.save()
    p.translate(x, y)
    p.rotate(-12)
    path = QPainterPath(QPointF(0, 8))
    path.cubicTo(-20, -6, -5, -14, 0, -3)
    path.cubicTo(9, -15, 15, -5, 0, 8)
    p.setPen(QPen(QColor('#f48778'), 2.6))
    p.setBrush(Qt.BrushStyle.NoBrush)
    p.drawPath(path)
    p.restore()


class Album(QWidget):
    def __init__(self, paths, mode=0):
        super().__init__()
        self.paths = paths
        self.mode = mode
        self.index = self.delta = 0
        self.frames = []
        self.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setAccessibleName(('侧边写真', '拍立得', '胶卷')[mode] + '，左右方向键切换')
        if mode == 2:
            self.offset = 0.0
            self.clock = QElapsedTimer()
            self.scroll_timer = QTimer(self)
            self.scroll_timer.setInterval(25)
            self.scroll_timer.timeout.connect(self.scroll_film)
        else:
            self.setToolTip('滚轮或左右键翻照片，也可以点击照片左右两侧')

    def set_paths(self, paths):
        self.paths = paths
        self.index = self.delta = 0
        if self.mode == 2:
            self.offset = 0.0
            self.scroll_timer.stop()
        self.setVisible(bool(paths))
        self.update()

    def enterEvent(self, event):
        super().enterEvent(event)
        if self.mode == 2 and len(self.paths) > 1:
            self.clock.start()
            self.scroll_timer.start()

    def leaveEvent(self, event):
        if self.mode == 2:
            self.scroll_timer.stop()
        super().leaveEvent(event)

    def hideEvent(self, event):
        if self.mode == 2:
            self.scroll_timer.stop()
        super().hideEvent(event)

    def scroll_film(self):
        elapsed = self.clock.nsecsElapsed()
        self.clock.restart()
        steps, self.offset = divmod(self.offset + elapsed / 4_000_000_000, 1)
        self.index = (self.index + int(steps)) % len(self.paths)
        self.update()

    def step(self, amount):
        if self.mode == 2:
            self.offset = 0.0
        self.index = (self.index + amount) % len(self.paths)
        self.update()

    def keyPressEvent(self, event):
        if event.key() in (Qt.Key.Key_Left, Qt.Key.Key_Right):
            self.step(1 if event.key() == Qt.Key.Key_Right else -1)
        else:
            super().keyPressEvent(event)

    def wheelEvent(self, event):
        angle = event.angleDelta()
        self.delta += angle.y() or angle.x()
        steps = int(self.delta / 120)
        self.delta -= steps * 120
        if steps: self.step(-steps)
        event.accept()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            if self.mode == 2:
                for rect, offset in self.frames:
                    if rect.contains(event.position()):
                        self.step(offset)
                        return
            else:
                self.step(1 if event.position().x() >= self.width()/2 else -1)

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
        p.setPen(Qt.PenStyle.NoPen)
        (self.portrait, self.instant, self.film)[self.mode](p)

    def portrait(self, p):
        w, h = self.width(), self.height()
        frame = QRectF(1, 1, w-2, h-2)
        edge = cover(p, self.paths[self.index], frame, 21)
        shade = QLinearGradient(0, h-110, 0, h)
        shade.setColorAt(0, QColor(14, 18, 25, 0))
        shade.setColorAt(1, QColor(14, 18, 25, 220))
        p.fillPath(edge, shade)
        p.setPen(QPen(QColor(255, 255, 255, 145), 1.4))
        p.drawPath(edge)
        p.setPen(QColor('#fff9ec'))
        heart(p, w/2, h-74)
        p.setFont(QFont('Segoe UI', 10, QFont.Weight.DemiBold))
        p.drawText(QRectF(0, h-53, w, 28), CENTER, f'{self.index+1:02}   /   {len(self.paths):02}')

        p.setPen(QPen(QColor('#fff9ec'), 1.6))
        for side in (-1, 1):
            x = w/2 + side*58
            for dy in (-5, 5):
                p.drawLine(QPointF(x, h-39), QPointF(x-side*5, h-39+dy))

    def instant(self, p):
        w = min(self.width()*.81, self.height()*.76)
        paper = QRectF(-w/2, -w*.55, w, w*1.1)
        p.translate(self.width()/2, self.height()/2+2)
        p.rotate(7)
        p.fillRect(paper.translated(6, 2), QColor('#dbdbd5'))
        p.rotate(-11)
        p.fillRect(paper.translated(2, 4), QColor(0, 0, 0, 45))
        p.fillRect(paper, QColor('#fffaf0'))
        cover(p, self.paths[self.index], paper.adjusted(9, 9, -9, -w*.21), 1)
        heart(p, 0, w*.44)
        p.rotate(9)
        p.fillRect(QRectF(-w*.24, -w*.55-8, w*.46, 18), QColor(250, 224, 167, 191))

    def film(self, p):
        w, h = self.width(), self.height()
        p.setBrush(QColor(14, 19, 24, 205))
        p.drawRoundedRect(QRectF(0, 0, w, h), 10, 10)
        for i in range(w//17):
            for y in (5, h-9):
                p.fillRect(QRectF(8+i*17, y, 7, 4), QColor(255, 240, 210, 125))
        count = min(5, len(self.paths))
        pitch = min((w-9)/count, (h-30)*1.7)
        self.frames = []
        left = (w-count*pitch)/2
        p.setClipRect(QRectF(left, 10, count*pitch, h-20))
        for i in range(count + int(self.offset > 0)):
            offset = i - count//2
            rect = QRectF(left + 3.5 + (i-self.offset)*pitch, 15, pitch-7, h-30)
            self.frames.append((rect.intersected(p.clipBoundingRect()), offset))
            focus = max(0, 1-abs(offset-self.offset))
            if focus:
                p.setOpacity(focus)
                p.fillRect(rect.adjusted(-3, -3, 3, 3), QColor('#ffdc93'))
            p.setOpacity(.78 + .22*focus)
            cover(p, self.paths[(self.index+offset) % len(self.paths)], rect, 2)
            p.setOpacity(1)
